import json
import sys
from certificate import CertificateGenerator

def main():
    if len(sys.argv) != 2:
        print("Usage: python verify.py <certificate_file.json>")
        sys.exit(1)

    cert_file = sys.argv[1]

    try:
        with open(cert_file, 'r') as f:
            cert_data = json.load(f)

        verifier = CertificateGenerator()
        is_valid = verifier.verify_certificate(cert_data)

        if is_valid:
            print("✓ Certificate is valid and authentic.")
            print(f"Target: {cert_data['target']}")
            print(f"Wipe Method: {cert_data['wipe_method']}")
            print(f"Timestamp: {cert_data['timestamp']}")
            print(f"Status: {cert_data['status']}")
        else:
            print("✗ Certificate verification failed!")

    except FileNotFoundError:
        print(f"Certificate file not found: {cert_file}")
    except json.JSONDecodeError:
        print("Invalid JSON format in certificate file.")
    except Exception as e:
        print(f"Verification error: {e}")

if __name__ == "__main__":
    main()