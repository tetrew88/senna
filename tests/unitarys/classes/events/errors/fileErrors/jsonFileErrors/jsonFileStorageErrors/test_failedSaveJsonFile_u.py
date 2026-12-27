"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStorageErrors.failedSaveJsonFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveJsonFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveJsonFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveJsonFile
    target = JsonFileTarget()
    mothers = (FailedSaveFile, JsonFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "jsonFileStorageError",
        "event": "failed save json file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save json file error",
        "classDescription": "class contained all basic information/functinality of a failed save json file error"
    }
