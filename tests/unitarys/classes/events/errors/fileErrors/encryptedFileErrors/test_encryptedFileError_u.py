"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileError
    target = EncryptedFileTarget()
    mothers = (EncryptedFileEvent, FileError)
    defaultValues = {
        "eventType": "encryptedFileError",
        "event": "encrypted file error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file error",
        "classDescription": "class contained all basic information/functinality of all encrypted file error of the core"
    }
