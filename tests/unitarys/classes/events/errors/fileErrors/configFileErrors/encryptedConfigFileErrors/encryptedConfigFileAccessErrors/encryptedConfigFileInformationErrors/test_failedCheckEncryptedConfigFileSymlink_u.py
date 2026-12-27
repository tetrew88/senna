"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.failedCheckEncryptedConfigFileSymlink import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckEncryptedConfigFileSymlink_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEncryptedConfigFileSymlink

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckEncryptedConfigFileSymlink
    target = EncryptedConfigFileTarget()
    mothers = (FailedCheckEncryptedFileSymlink, FailedCheckConfigFileSymlink, EncryptedConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "encryptedConfigFileInformationError",
        "event": "failed check encrypted config file symlink",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check encrypted config file symlink error",
        "classDescription": "class contained all basic information/functinality of a failed check encrypted config file symlink error"
    }
