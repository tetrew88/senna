"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStorageErrors.failedUnregisterJsonFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterJsonFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterJsonFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterJsonFile
    target = JsonFileTarget()
    mothers = (FailedUnregisterFile, JsonFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "jsonFileStorageError",
        "event": "failed unregister json file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister json file error",
        "classDescription": "class contained all basic information/functinality of a failed unregister json file error"
    }
