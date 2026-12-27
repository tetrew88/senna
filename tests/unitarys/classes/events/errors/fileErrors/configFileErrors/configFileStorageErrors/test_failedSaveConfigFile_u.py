"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStorageErrors.failedSaveConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveConfigFile
    target = ConfigFileTarget()
    mothers = (FailedSaveFile, ConfigFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "configFileStorageError",
        "event": "failed save config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save config file error",
        "classDescription": "class contained all basic information/functinality of a failed save config file error"
    }
