"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.failedCheckEncryptedConfigFileReadability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckEncryptedConfigFileReadability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEncryptedConfigFileReadability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckEncryptedConfigFileReadability
    target = EncryptedConfigFileTarget()
    mothers = (FailedCheckEncryptedFileReadability, FailedCheckConfigFileReadability, EncryptedConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "encryptedConfigFileInformationError",
        "event": "failed check encrypted config file readability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check encrypted config file readability error",
        "classDescription": "class contained all basic information/functinality of a failed check encrypted config file readability error"
    }
