"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStorageErrors.failedLoadJsonConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadJsonConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadJsonConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadJsonConfigFile
    target = JsonConfigFileTarget()
    mothers = (FailedLoadJsonFile, FailedLoadConfigFile, JsonConfigFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "jsonConfigFileStorageError",
        "event": "failed load json config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load json config file error",
        "classDescription": "class contained all basic information/functinality of a failed load json config file error"
    }
