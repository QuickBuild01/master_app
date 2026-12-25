import json
import os

import frappe

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")

MASTER_FILES = {
	"Organization Type": "organization_type.json",
	"Industry": "industry.json",
	"Organization Category": "organization_category.json",
	"Designation": "designation.json",
	"Address Type": "address_type.json",
	"Social Media Platform": "social_media_platform.json",
	"Document Type": "document_type.json",
}


def setup_master_data():
	for doctype, filename in MASTER_FILES.items():
		with open(os.path.join(DATA_DIR, filename)) as f:
			titles = json.load(f)

		for title in titles:
			if frappe.db.exists(doctype, title):
				continue
			frappe.get_doc({"doctype": doctype, "title": title}).insert(ignore_permissions=True)
			print(f"[master_app setup] {doctype}: '{title}' added")

	frappe.db.commit()
