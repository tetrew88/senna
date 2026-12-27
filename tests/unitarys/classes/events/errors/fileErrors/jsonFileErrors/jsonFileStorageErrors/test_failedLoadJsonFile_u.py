"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStorageErrors.failedLoadJsonFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadJsonFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadJsonFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadJsonFile
    target = JsonFileTarget()
    mothers = (FailedLoadFile, JsonFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "jsonFileStorageError",
        "event": "failed load json file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load json file error",
        "classDescription": "class contained all basic information/functinality of a failed load json file error"
    }
