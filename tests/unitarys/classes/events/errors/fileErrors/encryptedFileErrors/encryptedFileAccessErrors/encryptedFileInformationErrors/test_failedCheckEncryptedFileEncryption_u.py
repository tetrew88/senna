"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedCheckEncryptedFileEncryption import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckEncryptedFileEncryption_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEncryptedFileEncryption

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckEncryptedFileEncryption
    target = EncryptedFileTarget()
    mothers = (EncryptedFileInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "encryptedFileInformationError",
        "event": "failed check encrypted file encryption",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check encrypted file encryption error",
        "classDescription": "class contained all basic information/functinality of a failed check encrypted file encryption error"
    }
