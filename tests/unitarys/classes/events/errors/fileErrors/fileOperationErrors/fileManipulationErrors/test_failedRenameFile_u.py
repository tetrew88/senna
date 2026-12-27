"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileOperationErrors.fileManipulationErrors.failedRenameFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRenameFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRenameFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRenameFile
    target = FileTarget()
    mothers = (FileManipulationError,)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "rename",
        "eventType": "fileManipulationError",
        "event": "failed rename file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed rename file error",
        "classDescription": "class contained all basic information/functinality of a failed rename file error"
    }
