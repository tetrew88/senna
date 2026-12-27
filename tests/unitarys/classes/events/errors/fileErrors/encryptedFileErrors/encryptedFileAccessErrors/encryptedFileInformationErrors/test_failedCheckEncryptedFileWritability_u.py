"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedCheckEncryptedFileWritability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckEncryptedFileWritability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEncryptedFileWritability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckEncryptedFileWritability
    target = EncryptedFileTarget()
    mothers = (FailedCheckFileWritability, EncryptedFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "encryptedFileInformationError",
        "event": "failed check encrypted file writability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check encrypted file writability error",
        "classDescription": "class contained all basic information/functinality of a failed check encrypted file writability error"
    }
