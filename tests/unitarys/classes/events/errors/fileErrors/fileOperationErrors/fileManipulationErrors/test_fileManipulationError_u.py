"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileOperationErrors.fileManipulationErrors.fileManipulationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileManipulationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileManipulationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileManipulationError
    target = FileTarget()
    mothers = (FileManipulationEvent, FileOperationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "",
        "eventType": "fileManipulationError",
        "event": "file manipulation error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of file manipulation error",
        "classDescription": "class contained all basic information/functinality of all file manipulation error of the core"
    }
