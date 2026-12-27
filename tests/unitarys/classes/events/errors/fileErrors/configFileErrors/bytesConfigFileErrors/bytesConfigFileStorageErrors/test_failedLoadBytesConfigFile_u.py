"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStorageErrors.failedLoadBytesConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadBytesConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadBytesConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadBytesConfigFile
    target = BytesConfigFileTarget()
    mothers = (FailedLoadBytesFile, FailedLoadConfigFile, BytesConfigFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "bytesConfigFileStorageError",
        "event": "failed load bytes config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load bytes config file error",
        "classDescription": "class contained all basic information/functinality of a failed load bytes config file error"
    }
