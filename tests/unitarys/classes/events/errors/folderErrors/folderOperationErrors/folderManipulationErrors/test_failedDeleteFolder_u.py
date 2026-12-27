"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderOperationErrors.folderManipulationErrors.failedDeleteFolder import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeleteFolder_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeleteFolder

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeleteFolder
    target = FolderTarget()
    mothers = (FolderManipulationError,)
    defaultValues = {
        "destinationPath": "",
        "folderAction": "delete",
        "eventType": "folderManipulationError",
        "event": "failed delete folder",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed delete folder error",
        "classDescription": "class contained all basic information/functinality of a failed delete folder error"
    }
