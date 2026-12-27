"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileOperationErrors.jsonFileManipulationErrors.failedMoveJsonFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedMoveJsonFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedMoveJsonFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedMoveJsonFile
    target = JsonFileTarget()
    mothers = (FailedMoveFile, JsonFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "move",
        "eventType": "jsonFileManipulationError",
        "event": "failed move json file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed move json file error",
        "classDescription": "class contained all basic information/functinality of a failed move json file error"
    }
