"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStorageErrors.failedRegisterBytesConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterBytesConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterBytesConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterBytesConfigFile
    target = BytesConfigFileTarget()
    mothers = (FailedRegisterBytesFile, FailedRegisterConfigFile, BytesConfigFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "bytesConfigFileStorageError",
        "event": "failed register bytes config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register bytes config file error",
        "classDescription": "class contained all basic information/functinality of a failed register bytes config file error"
    }
