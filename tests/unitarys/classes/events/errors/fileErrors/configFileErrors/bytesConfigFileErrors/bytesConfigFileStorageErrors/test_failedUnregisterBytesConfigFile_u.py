"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStorageErrors.failedUnregisterBytesConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterBytesConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterBytesConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterBytesConfigFile
    target = BytesConfigFileTarget()
    mothers = (FailedUnregisterBytesFile, FailedUnregisterConfigFile, BytesConfigFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "bytesConfigFileStorageError",
        "event": "failed unregister bytes config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister bytes config file error",
        "classDescription": "class contained all basic information/functinality of a failed unregister bytes config file error"
    }
