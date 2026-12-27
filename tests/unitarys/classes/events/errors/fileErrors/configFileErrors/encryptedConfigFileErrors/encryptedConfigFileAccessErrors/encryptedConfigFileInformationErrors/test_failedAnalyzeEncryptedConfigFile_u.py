"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.failedAnalyzeEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAnalyzeEncryptedConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAnalyzeEncryptedConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAnalyzeEncryptedConfigFile
    target = EncryptedConfigFileTarget()
    mothers = (FailedAnalyzeEncryptedFile, EncryptedConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "analyze",
        "eventType": "encryptedConfigFileInformationError",
        "event": "failed analyze encrypted config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed analyze encrypted config file error",
        "classDescription": "class contained all basic information/functinality of a failed analyze encrypted config file error"
    }
