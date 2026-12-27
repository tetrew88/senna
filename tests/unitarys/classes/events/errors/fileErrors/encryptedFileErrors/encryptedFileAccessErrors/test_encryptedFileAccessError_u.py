"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileAccessError
    target = EncryptedFileTarget()
    mothers = (FileAccessError, EncryptedFileError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "encryptedFileAccessError",
        "event": "encrypted file access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of encrypted file access error",
        "classDescription": "class contained all basic information/functinality of all encrypted file access error of the core"
    }
