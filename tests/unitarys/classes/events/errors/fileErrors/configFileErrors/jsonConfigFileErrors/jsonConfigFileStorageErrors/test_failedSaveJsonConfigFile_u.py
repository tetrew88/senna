"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStorageErrors.failedSaveJsonConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveJsonConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveJsonConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveJsonConfigFile
    target = JsonConfigFileTarget()
    mothers = (FailedSaveJsonFile, FailedSaveConfigFile, JsonConfigFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "jsonConfigFileStorageError",
        "event": "failed save json config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save json config file error",
        "classDescription": "class contained all basic information/functinality of a failed save json config file error"
    }
