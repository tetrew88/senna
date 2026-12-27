"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedCheckEncryptedFileExistence import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckEncryptedFileExistence_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEncryptedFileExistence

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckEncryptedFileExistence
    target = EncryptedFileTarget()
    mothers = (FailedCheckFileExistence, EncryptedFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "encryptedFileInformationError",
        "event": "failed check encrypted file existence",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check encrypted file existence error",
        "classDescription": "class contained all basic information/functinality of a failed check encrypted file existence error"
    }
