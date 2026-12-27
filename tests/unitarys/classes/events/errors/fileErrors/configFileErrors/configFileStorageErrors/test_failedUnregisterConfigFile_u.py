"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStorageErrors.failedUnregisterConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterConfigFile
    target = ConfigFileTarget()
    mothers = (FailedUnregisterFile, ConfigFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "configFileStorageError",
        "event": "failed unregister config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister config file error",
        "classDescription": "class contained all basic information/functinality of a failed unregister config file error"
    }
