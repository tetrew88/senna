"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedCheckEncryptedFileReadability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckEncryptedFileReadability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEncryptedFileReadability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckEncryptedFileReadability
    target = EncryptedFileTarget()
    mothers = (FailedCheckFileReadability, EncryptedFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "encryptedFileInformationError",
        "event": "failed check encrypted file readability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check encrypted file readability error",
        "classDescription": "class contained all basic information/functinality of a failed check encrypted file readability error"
    }
