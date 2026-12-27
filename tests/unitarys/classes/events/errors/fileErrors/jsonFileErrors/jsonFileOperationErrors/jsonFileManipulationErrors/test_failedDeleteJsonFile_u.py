"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileOperationErrors.jsonFileManipulationErrors.failedDeleteJsonFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeleteJsonFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeleteJsonFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeleteJsonFile
    target = JsonFileTarget()
    mothers = (FailedDeleteFile, JsonFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "delete",
        "eventType": "jsonFileManipulationError",
        "event": "failed delete json file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed delete json file error",
        "classDescription": "class contained all basic information/functinality of a failed delete json file error"
    }
