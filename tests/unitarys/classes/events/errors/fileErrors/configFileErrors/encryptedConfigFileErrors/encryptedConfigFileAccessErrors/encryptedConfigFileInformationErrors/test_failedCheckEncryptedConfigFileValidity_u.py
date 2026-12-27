"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.failedCheckEncryptedConfigFileValidity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckEncryptedConfigFileValidity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEncryptedConfigFileValidity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckEncryptedConfigFileValidity
    target = EncryptedConfigFileTarget()
    mothers = (FailedCheckConfigFileValidity, EncryptedConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "encryptedConfigFileInformationError",
        "event": "failed check encrypted config file validity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check encrypted config file validity error",
        "classDescription": "class contained all basic information/functinality of a failed check encrypted config file validity error"
    }
