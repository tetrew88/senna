"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileOperationErrors.jsonFileManipulationErrors.failedRenameJsonFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRenameJsonFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRenameJsonFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRenameJsonFile
    target = JsonFileTarget()
    mothers = (FailedRenameFile, JsonFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "rename",
        "eventType": "jsonFileManipulationError",
        "event": "failed rename json file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed rename json file error",
        "classDescription": "class contained all basic information/functinality of a failed rename json file error"
    }
