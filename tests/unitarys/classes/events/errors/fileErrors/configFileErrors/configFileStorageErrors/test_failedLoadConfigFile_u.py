"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStorageErrors.failedLoadConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadConfigFile
    target = ConfigFileTarget()
    mothers = (FailedLoadFile, ConfigFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "configFileStorageError",
        "event": "failed load config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load config file error",
        "classDescription": "class contained all basic information/functinality of a failed load config file error"
    }
