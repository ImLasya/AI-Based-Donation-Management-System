import unittest
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from services.donation_eligibility_service import DonationEligibilityService

class TestDetectionPipeline(unittest.TestCase):

    def test_category_mapping_clothing(self):
        self.assertEqual(DonationEligibilityService.get_donation_category("tshirt"), "Clothing")
        self.assertEqual(DonationEligibilityService.get_donation_category("jeans"), "Clothing")
        self.assertTrue(DonationEligibilityService.is_donatable("tshirt"))

    def test_category_mapping_education(self):
        self.assertEqual(DonationEligibilityService.get_donation_category("book"), "Education")
        self.assertEqual(DonationEligibilityService.get_donation_category("pen"), "Education")
        self.assertTrue(DonationEligibilityService.is_donatable("pen"))

    def test_category_mapping_electronics(self):
        self.assertEqual(DonationEligibilityService.get_donation_category("laptop"), "Electronics")
        self.assertEqual(DonationEligibilityService.get_donation_category("phone"), "Electronics")
        self.assertTrue(DonationEligibilityService.is_donatable("laptop"))

    def test_unknown_object_fallback(self):
        unknown_label = "unknown_quantum_device_99"
        cat = DonationEligibilityService.get_donation_category(unknown_label)
        donatable = DonationEligibilityService.is_donatable(unknown_label)
        status = DonationEligibilityService.classify_detection(unknown_label)

        self.assertEqual(cat, "Other")
        self.assertFalse(donatable)
        self.assertEqual(status, "REVIEW_REQUIRED")

    def test_label_normalization(self):
        self.assertEqual(DonationEligibilityService.normalize_label("T-Shirt"), "t shirt")
        self.assertEqual(DonationEligibilityService.get_display_label("tshirt"), "T-Shirt")
        self.assertEqual(DonationEligibilityService.get_display_label("cell phone"), "Mobile Phone")

    def test_rejection_reasons(self):
        self.assertEqual(DonationEligibilityService.get_rejection_reason("person"), "ignored because it is a person")
        self.assertEqual(DonationEligibilityService.get_rejection_reason("car"), "ignored because it is a vehicle")

if __name__ == "__main__":
    unittest.main()
