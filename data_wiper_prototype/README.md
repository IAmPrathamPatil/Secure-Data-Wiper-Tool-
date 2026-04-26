# Secure Data Wiper Pro

A professional-grade secure data wiping application with NIST SP 800-88 compliance and modern UI.

## Features

### 🔒 Security & Compliance
- **NIST SP 800-88 Compliant** secure erase methods
- **Multiple Wipe Algorithms**:
  - DoD 5220.22-M (3 passes)
  - Gutmann Method (35 passes)
  - Single Pass (quick wipe)
- **Digital Certificates** with cryptographic signing
- **Third-party Verification** capability

### 🖥️ Professional User Interface
- **Custom Application Icon** with professional security shield design
- **Dual Theme Support** with Light/Dark mode toggle button
- **Professional Color Schemes** using corporate blue palette
- **Structured Layout** with organized sections and containers
- **Enhanced Typography** with professional fonts and spacing
- **Responsive Design** that works in any window size
- **Professional Button Placement** with clear visual hierarchy
- **Real-time Progress** with styled progress bars
- **Confirmation Dialogs** with professional styling

### 🛠️ Technical Features
- **Cross-platform** (Windows, Linux, Android extensible)
- **Offline Usability** (portable executable)
- **Hidden Storage Support** (HPA/DCO, SSD sectors - framework ready)
- **Comprehensive Logging** for audit trails
- **Threaded Operations** for non-blocking UI

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python main.py
```

Or use the portable launcher:
```bash
run.bat
```

## Usage

1. **Launch** the application with professional icon
2. **Toggle Theme** using the Dark Mode button in the header (🌙 Dark Mode / ☀️ Light Mode)
3. **Select Target** directory using the Browse button
4. **Choose Wipe Method** from the dropdown (DoD, Gutmann, or Single Pass)
5. **Enable Certificate** generation (recommended for verification)
6. **Click the prominent "🗑️ START SECURE WIPE" button**
7. **Confirm** the security warning dialog
8. **Monitor Progress** in the professional progress bar
9. **Verify** certificates using the verification tool

## Certificate Verification

Third parties can verify wipe certificates:

```bash
python verify.py certificates/wipe_certificate_directory.json
```

**Note:** All certificates are automatically stored in the `certificates/` folder for better organization.

## Architecture

```
data_wiper_prototype/
├── main.py          # Professional Tkinter GUI with dark mode
├── wiper.py         # Core wiping engine
├── certificate.py   # Digital certificate system
├── logger.py        # Audit logging
├── verify.py        # Third-party verification
├── certificates/    # Organized certificate storage folder
├── app_icon.ico     # Professional application icon
├── app_icon.png     # Icon reference image
├── run.bat          # Professional launcher
└── requirements.txt # Dependencies
```

## Security Notes

- ⚠️ **Backup Important Data** before testing
- 🔑 Requires admin privileges for full drive access
- 🛡️ Hidden area wiping requires additional low-level APIs
- 📋 Production use should implement hardware security modules

## Compliance

- ✅ NIST SP 800-88 Guidelines
- ✅ Secure Erase Standards
- ✅ Digital Signature Verification
- ✅ Audit Trail Requirements

## Development

Built with:
- **Tkinter** for GUI
- **Cryptography** library for signing
- **ReportLab** for PDF certificates
- **PyWin32** for Windows integration

## License

Professional data wiping tool for secure IT asset disposal.