"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileOperationErrors.fileManipulationErrors.failedMoveFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedMoveFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedMoveFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedMoveFile
    target = FileTarget()
    mothers = (FileManipulationError,)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "move",
        "eventType": "fileManipulationError",
        "event": "failed move file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed move file error",
        "classDescription": "class contained all basic information/functinality of a failed move file error"
    }
