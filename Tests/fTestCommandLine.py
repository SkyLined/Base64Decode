import os, subprocess, sys, tempfile;

def fTestCommandLine():
  sProgramPath = os.path.join(os.path.dirname(os.path.dirname(__file__)), "Base64Decode.py");
  with tempfile.TemporaryDirectory(prefix = "base64decode-test-") as sFolderPath:
    oResult = subprocess.run(
      [sys.executable, "-B", sProgramPath, "SGVsbG8="],
      cwd = sFolderPath,
      capture_output = True,
      text = True,
      check = True,
    );
    assert oResult.stdout.strip() == "b'Hello'", oResult.stdout;

    sInputFilePath = os.path.join(sFolderPath, "SGVsbG8=");
    with open(sInputFilePath, "wb") as oInputFile:
      oInputFile.write(b"V29ybGQ=");
    oResult = subprocess.run(
      [sys.executable, "-B", sProgramPath, "SGVsbG8="],
      cwd = sFolderPath,
      capture_output = True,
      text = True,
      check = True,
    );
    assert oResult.stdout.strip() == "b'World'", oResult.stdout;
