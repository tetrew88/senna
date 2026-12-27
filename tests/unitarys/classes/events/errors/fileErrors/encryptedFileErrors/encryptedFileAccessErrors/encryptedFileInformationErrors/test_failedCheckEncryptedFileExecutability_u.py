"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedCheckEncryptedFileExecutability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckEncryptedFileExecutability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEncryptedFileExecutability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckEncryptedFileExecutability
    target = EncryptedFileTarget()
    mothers = (FailedCheckFileExecutability, EncryptedFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "encryptedFileInformationError",
        "event": "failed check encrypted file executability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check encrypted file executability error",
        "classDescription": "class contained all basic information/functinality of a failed check encrypted file executability error"
    }
