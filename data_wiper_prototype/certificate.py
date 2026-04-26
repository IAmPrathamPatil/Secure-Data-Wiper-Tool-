import json
import hashlib
from datetime import datetime
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import serialization
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from typing import Dict, Any
from logger import wipe_logger

class CertificateGenerator:
    def __init__(self):
        # Generate a private key for signing (in production, use a proper key management system)
        self.private_key = rsa.generate_private_key(
            public_exponent=65537,
            key_size=2048,
        )
        self.public_key = self.private_key.public_key()

    def generate_certificate_data(self, target_path: str, wipe_method: str, timestamp: datetime) -> Dict[str, Any]:
        """Generate the certificate data dictionary."""
        data = {
            "target": target_path,
            "wipe_method": wipe_method,
            "timestamp": timestamp.isoformat(),
            "software_version": "Data Wiper Prototype v1.0",
            "compliance": "NIST SP 800-88",
            "status": "Wipe Completed Successfully"
        }

        # Create a hash of the data for signing
        data_str = json.dumps(data, sort_keys=True)
        data_hash = hashlib.sha256(data_str.encode()).digest()

        # Sign the hash
        signature = self.private_key.sign(
            data_hash,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )

        data["signature"] = signature.hex()
        data["public_key"] = self.public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        ).decode()

        return data

    def generate_json_certificate(self, target_path: str, wipe_method: str, output_path: str) -> bool:
        """Generate a JSON certificate file."""
        try:
            timestamp = datetime.now()
            data = self.generate_certificate_data(target_path, wipe_method, timestamp)

            with open(output_path, 'w') as f:
                json.dump(data, f, indent=2)

            wipe_logger.log_certificate_generated("JSON", output_path)
            return True
        except Exception as e:
            wipe_logger.log_error(f"Error generating JSON certificate for {target_path}", e)
            return False

    def generate_pdf_certificate(self, target_path: str, wipe_method: str, output_path: str) -> bool:
        """Generate a PDF certificate file."""
        try:
            timestamp = datetime.now()
            data = self.generate_certificate_data(target_path, wipe_method, timestamp)

            doc = SimpleDocTemplate(output_path, pagesize=letter)
            styles = getSampleStyleSheet()
            story = []

            # Title
            story.append(Paragraph("Data Wipe Certificate", styles['Title']))
            story.append(Spacer(1, 12))

            # Certificate details
            story.append(Paragraph(f"<b>Target:</b> {data['target']}", styles['Normal']))
            story.append(Paragraph(f"<b>Wipe Method:</b> {data['wipe_method']}", styles['Normal']))
            story.append(Paragraph(f"<b>Timestamp:</b> {data['timestamp']}", styles['Normal']))
            story.append(Paragraph(f"<b>Status:</b> {data['status']}", styles['Normal']))
            story.append(Paragraph(f"<b>Compliance:</b> {data['compliance']}", styles['Normal']))
            story.append(Spacer(1, 12))

            # Signature info
            story.append(Paragraph("<b>Digital Signature:</b>", styles['Normal']))
            story.append(Paragraph(f"Signature: {data['signature'][:64]}...", styles['Normal']))
            story.append(Spacer(1, 12))

            # Warning
            story.append(Paragraph("<b>Warning:</b> This certificate verifies that a data wipe operation was performed. "
                                 "Third parties can verify the signature using the included public key.", styles['Normal']))

            doc.build(story)
            wipe_logger.log_certificate_generated("PDF", output_path)
            return True
        except Exception as e:
            wipe_logger.log_error(f"Error generating PDF certificate for {target_path}", e)
            return False

    def verify_certificate(self, certificate_data: Dict[str, Any]) -> bool:
        """Verify the signature of a certificate."""
        try:
            # Extract data without signature
            verify_data = {k: v for k, v in certificate_data.items() if k not in ['signature', 'public_key']}
            data_str = json.dumps(verify_data, sort_keys=True)
            data_hash = hashlib.sha256(data_str.encode()).digest()

            # Load public key
            public_key = serialization.load_pem_public_key(certificate_data['public_key'].encode())

            # Verify signature
            public_key.verify(
                bytes.fromhex(certificate_data['signature']),
                data_hash,
                padding.PSS(
                    mgf=padding.MGF1(hashes.SHA256()),
                    salt_length=padding.PSS.MAX_LENGTH
                ),
                hashes.SHA256()
            )
            return True
        except Exception as e:
            print(f"Certificate verification failed: {e}")
            return False