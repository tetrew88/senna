"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderOperationErrors.folderManipulationErrors.folderManipulationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderManipulationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderManipulationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderManipulationError
    target = FolderTarget()
    mothers = (FolderManipulationEvent, FolderOperationError)
    defaultValues = {
        "destinationPath": "",
        "folderAction": "",
        "eventType": "folderManipulationError",
        "event": "folder manipulation error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of folder manipulation error",
        "classDescription": "class contained all basic information/functinality of all folder manipulation error of the core"
    }
