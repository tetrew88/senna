"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderOperationErrors.folderManipulationErrors.failedRenameFolder import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRenameFolder_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRenameFolder

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRenameFolder
    target = FolderTarget()
    mothers = (FolderManipulationError,)
    defaultValues = {
        "destinationPath": "",
        "folderAction": "rename",
        "eventType": "folderManipulationError",
        "event": "failed rename folder",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed rename folder error",
        "classDescription": "class contained all basic information/functinality of a failed rename folder error"
    }
