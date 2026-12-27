"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileOperationErrors.jsonFileManipulationErrors.failedCopyJsonFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCopyJsonFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCopyJsonFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCopyJsonFile
    target = JsonFileTarget()
    mothers = (FailedCopyFile, JsonFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "copy",
        "eventType": "jsonFileManipulationError",
        "event": "failed copy json file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed copy json file error",
        "classDescription": "class contained all basic information/functinality of a failed copy json file error"
    }
