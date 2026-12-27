"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStorageErrors.failedSaveBytesConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveBytesConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveBytesConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveBytesConfigFile
    target = BytesConfigFileTarget()
    mothers = (FailedSaveBytesFile, FailedSaveConfigFile, BytesConfigFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "bytesConfigFileStorageError",
        "event": "failed save bytes config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save bytes config file error",
        "classDescription": "class contained all basic information/functinality of a failed save bytes config file error"
    }
