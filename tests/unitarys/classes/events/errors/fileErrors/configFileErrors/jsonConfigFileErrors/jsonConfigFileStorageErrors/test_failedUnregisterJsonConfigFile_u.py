"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStorageErrors.failedUnregisterJsonConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterJsonConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterJsonConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterJsonConfigFile
    target = JsonConfigFileTarget()
    mothers = (FailedUnregisterJsonFile, FailedUnregisterConfigFile, JsonConfigFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "jsonConfigFileStorageError",
        "event": "failed unregister json config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister json config file error",
        "classDescription": "class contained all basic information/functinality of a failed unregister json config file error"
    }
