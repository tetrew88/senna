"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.failedCheckEncryptedConfigFileExecutability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckEncryptedConfigFileExecutability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEncryptedConfigFileExecutability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckEncryptedConfigFileExecutability
    target = EncryptedConfigFileTarget()
    mothers = (FailedCheckEncryptedFileExecutability, FailedCheckConfigFileExecutability, EncryptedConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "encryptedConfigFileInformationError",
        "event": "failed check encrypted config file executability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check encrypted config file executability error",
        "classDescription": "class contained all basic information/functinality of a failed check encrypted config file executability error"
    }
