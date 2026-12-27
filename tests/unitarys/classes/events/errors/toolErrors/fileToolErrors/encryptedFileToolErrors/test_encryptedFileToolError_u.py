"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.fileToolErrors.encryptedFileToolErrors.encryptedFileToolError import *
from classes.tools.fileTools.encryptedFileTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileToolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileToolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileToolError
    target = ToolTarget(EncryptedFileTool)
    mothers = (EncryptedFileToolEvent, FileToolError)
    defaultValues = {
        "filePath": "",
        "fileAction": "",
        "eventType": "encryptedFileToolError",
        "event": "encrypted file tool error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file tool error",
        "classDescription": "class contained all basic information/functinality of all encrypted file tool error of the core"
    }
