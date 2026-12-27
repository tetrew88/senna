"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.invalidEncryptedFileFormat import *
from tests.commons.commonTargetEventTests_u import *

class Test_invalidEncryptedFileFormat_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InvalidEncryptedFileFormat

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InvalidEncryptedFileFormat
    target = EncryptedFileTarget()
    mothers = (EncryptedFileAccessError,)
    defaultValues = {
        "expectedFormat": "",
        "accessorName": "",
        "accessType": "check",
        "eventType": "encryptedFileAccessError",
        "event": "invalid encrypted file format",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of invalid encrypted file format error",
        "classDescription": "class contained all basic information/functinality of a invalid encrypted file format error"
    }
