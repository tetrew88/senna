"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStorageErrors.failedRegisterJsonConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterJsonConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterJsonConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterJsonConfigFile
    target = JsonConfigFileTarget()
    mothers = (FailedRegisterJsonFile, FailedRegisterConfigFile, JsonConfigFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "jsonConfigFileStorageError",
        "event": "failed register json config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register json config file error",
        "classDescription": "class contained all basic information/functinality of a failed register json config file error"
    }
