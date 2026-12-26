
import os, sys;

sModulePath = os.path.dirname(__file__);
sys.path = [sModulePath] + [sPath for sPath in sys.path if sPath.lower() != sModulePath.lower()];
from fInitializeProduct import fInitializeProduct;
fInitializeProduct();

from mBase64 import fsbBase64Decode;

gsbJWTKey = b"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_=";

from mExitCodes import *;

if __name__ == "__main__":
  sInputFilePath = None;
  sOutputFilePath = None;
  bDebug = False;
  sb0Key = None;
  for sArgument in sys.argv[1:]:
    if sArgument in ["--help", "-h", "-?", "/help", "/h", "/?"]:
      print("Usage: Base64Decode [input file or Base64 data] [output file] [--debug] [--key[=<65 chars>]]");
      sys.exit(guExitCodeSuccess);
    elif sArgument == "--debug":
      bDebug = True;
    elif sArgument == "--key":
      sb0Key = b"";
    elif sArgument.startswith == "--key=":
      sb0Key = bytes(sArgument[len("--key="):], "utf-8");
    elif sInputFilePath is None:
      sInputFilePath = sArgument;
    elif sOutputFilePath is None:
      sOutputFilePath = sArgument;
    else:
      print("Superfluous argument: %s" % sArgument);
  
  if sb0Key == b"":
    print("Please enter 65 character key (64 data + 1 padding):");
    sb0Key = bytes(input(""), "ascii");
  assert sb0Key is None or len(sb0Key) == 65, \
      "Key must be 65 characters, not %d" % len(sb0Key);
  
  if sInputFilePath:
    if os.path.isfile(sInputFilePath):
      try:
        with open(sys.argv[1], "rb") as oInputFile:
          sbBase64EncodedData = oInputFile.read();
      except:
        print("Cannot read from input file %s!" % sys.argv[1]);
        sys.exit(guExitCodeCannotReadFromFileSystem);
    else:
      sbBase64EncodedData = bytes(sInputFilePath, "utf-8");
    sbDecodedData = fsbBase64Decode(sbBase64EncodedData, sb0Key = sb0Key, bDebug = bDebug);
    if sOutputFilePath:
      try:
        oOutputFile = open(sys.argv[2], "wb");
        oOutputFile.write(sbDecodedData);
        oOutputFile.close();
      except:
        print("Cannot write to output file %s!" % sys.argv[1]);
        sys.exit(guExitCodeCannotWriteToFileSystem);
    else:
      print(sbDecodedData);
  else:
    print("Please enter base 64 encoded data. Terminate input with an empty line:");
    while 1:
      sInput = input("> ");
      if sInput == "": break;
      print();
      asJWT = sInput.split(".");
      if not sb0Key and len(asJWT) == 3:
        # This looks like a JWT, let's try decoding it:
        try:
          asbDecodedData = [
            fsbBase64Decode(bytes(sInputBlob, "ascii"), sb0Key = gsbJWTKey, bDebug = bDebug)
            for sInputBlob in asJWT
          ];
        except Exception as oException:
          pass;
        else:
          print("Found JWT data:");
          print("• Header: " + str(asbDecodedData[0], "utf-8"));
          print("• Payload: " + str(asbDecodedData[1], "utf-8"));
          print("• Signature: " + repr(asbDecodedData[2])[1:]);
          continue;
      sbDecodedData = fsbBase64Decode(sbBase64EncodedData, sb0Key = sb0Key, bDebug = bDebug);
      print(str(sbDecodedData, "utf-8"));
