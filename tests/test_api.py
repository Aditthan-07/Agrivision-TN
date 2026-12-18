import io
from pathlib import Path
import sys
import unittest

from fastapi.testclient import TestClient
from PIL import Image

BASE_DIR = Path(__file__).resolve().parents[1]
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from api.main import app


class TestAgriVisionAPI(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.client = TestClient(app)

    def test_root_and_health(self):
        root_res = self.client.get("/")
        self.assertEqual(root_res.status_code, 200)
        root_data = root_res.json()
        self.assertEqual(root_data["status"], "online")
        self.assertEqual(root_data["districts_covered"], 38)

        health_res = self.client.get("/health")
        self.assertEqual(health_res.status_code, 200)
        self.assertEqual(health_res.json()["status"], "healthy")

    def test_yield_predict_valid_and_zero_rainfall(self):
        zero_payload = {
            "district": "Thanjavur",
            "crop": "Paddy",
            "area_hectares": 2.0,
            "rainfall_mm": 0.0,
        }
        res_zero = self.client.post("/api/yield/predict", json=zero_payload)
        self.assertEqual(res_zero.status_code, 200)
        data_zero = res_zero.json()
        self.assertEqual(data_zero["district"], "Thanjavur")
        self.assertEqual(data_zero["rainfall_used_mm"], 0.0)
        self.assertGreaterEqual(data_zero["predicted_total_yield_tonnes"], 0.0)

        normal_res = self.client.post(
            "/api/yield/predict",
            json={"district": "Thanjavur", "crop": "Paddy", "area_hectares": 2.0, "rainfall_mm": 950.0},
        )
        self.assertEqual(normal_res.status_code, 200)
        self.assertGreater(normal_res.json()["predicted_total_yield_tonnes"], 0.0)

    def test_yield_predict_validation_and_unknown_district(self):
        bad_area = self.client.post(
            "/api/yield/predict",
            json={"district": "Thanjavur", "crop": "Paddy", "area_hectares": 0},
        )
        self.assertEqual(bad_area.status_code, 422)

        missing = self.client.post(
            "/api/yield/predict",
            json={"district": "Atlantis", "crop": "Paddy", "area_hectares": 1.0},
        )
        self.assertEqual(missing.status_code, 404)

    def test_yield_lists(self):
        crops = self.client.get("/api/yield/crops")
        self.assertEqual(crops.status_code, 200)
        self.assertIn("Paddy", crops.json()["crops"])

        districts = self.client.get("/api/yield/districts")
        self.assertEqual(districts.status_code, 200)
        self.assertEqual(len(districts.json()["districts"]), 38)

    def test_disease_detect_invalid_and_valid_upload(self):
        bad_ext = self.client.post(
            "/api/disease/detect",
            files={"file": ("notes.txt", b"hello", "text/plain")},
        )
        self.assertEqual(bad_ext.status_code, 400)

        corrupt = self.client.post(
            "/api/disease/detect",
            files={"file": ("leaf.png", b"not-a-png", "image/png")},
        )
        self.assertEqual(corrupt.status_code, 400)

        img = Image.new("RGBA", (64, 64), color=(34, 139, 34, 255))
        buf = io.BytesIO()
        img.save(buf, format="PNG")
        buf.seek(0)

        ok = self.client.post(
            "/api/disease/detect",
            files={"file": ("leaf.png", buf.getvalue(), "image/png")},
        )
        self.assertEqual(ok.status_code, 200)
        data = ok.json()
        self.assertIn("disease", data)
        self.assertIn("treatment", data)

        # Clean up uploaded test file
        rel_url = data.get("image_url", "").lstrip("/")
        if rel_url:
            uploaded = BASE_DIR / rel_url
            if uploaded.exists():
                uploaded.unlink()

    def test_advisory_and_stats_and_schemes(self):
        adv_ok = self.client.post(
            "/api/advisory/get",
            json={"district": "Coimbatore", "crop": "Maize", "month": 7, "soil_ph": 6.8},
        )
        self.assertEqual(adv_ok.status_code, 200)
        self.assertGreaterEqual(len(adv_ok.json()["advisory"]), 4)

        adv_bad_month = self.client.post(
            "/api/advisory/get",
            json={"district": "Coimbatore", "crop": "Maize", "month": 13},
        )
        self.assertEqual(adv_bad_month.status_code, 422)

        adv_missing = self.client.post(
            "/api/advisory/get",
            json={"district": "Unknown", "crop": "Maize", "month": 6},
        )
        self.assertEqual(adv_missing.status_code, 404)

        overview = self.client.get("/api/stats/overview")
        self.assertEqual(overview.status_code, 200)
        self.assertEqual(overview.json()["total_districts"], 38)

        dist_missing = self.client.get("/api/stats/district/Unknown")
        self.assertEqual(dist_missing.status_code, 404)

        dist_ci = self.client.get("/api/stats/district/coimbatore")
        self.assertEqual(dist_ci.status_code, 200)
        self.assertEqual(dist_ci.json()["district"], "Coimbatore")

        all_dists = self.client.get("/api/stats/all-districts")
        self.assertEqual(all_dists.status_code, 200)
        self.assertEqual(len(all_dists.json()["districts"]), 38)

        neg_rain = self.client.post(
            "/api/yield/predict",
            json={"district": "Thanjavur", "crop": "Paddy", "area_hectares": 1.0, "rainfall_mm": -5.0},
        )
        self.assertEqual(neg_rain.status_code, 422)

        schemes = self.client.get("/api/schemes/all")
        self.assertEqual(schemes.status_code, 200)
        self.assertGreater(schemes.json()["total"], 0)

    def test_empty_disease_filename_and_schemes_fields(self):
        empty_file = self.client.post(
            "/api/disease/detect",
            files={"file": ("", b"not-an-image", "image/png")},
        )
        self.assertIn(empty_file.status_code, (400, 422))

        schemes = self.client.get("/api/schemes/all").json()["schemes"]
        self.assertTrue(all("name" in s for s in schemes))


if __name__ == "__main__":
    unittest.main()
