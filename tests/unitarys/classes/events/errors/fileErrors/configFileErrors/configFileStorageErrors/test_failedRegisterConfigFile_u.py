"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStorageErrors.failedRegisterConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterConfigFile
    target = ConfigFileTarget()
    mothers = (FailedRegisterFile, ConfigFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "configFileStorageError",
        "event": "failed register config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register config file error",
        "classDescription": "class contained all basic information/functinality of a failed register config file error"
    }
