"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStorageErrors.failedRegisterJsonFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterJsonFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterJsonFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterJsonFile
    target = JsonFileTarget()
    mothers = (FailedRegisterFile, JsonFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "jsonFileStorageError",
        "event": "failed register json file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register json file error",
        "classDescription": "class contained all basic information/functinality of a failed register json file error"
    }
