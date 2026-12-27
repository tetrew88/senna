"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderOperationErrors.folderManipulationErrors.failedCopyFolder import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCopyFolder_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCopyFolder

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCopyFolder
    target = FolderTarget()
    mothers = (FolderManipulationError,)
    defaultValues = {
        "destinationPath": "",
        "folderAction": "copy",
        "eventType": "folderManipulationError",
        "event": "failed copy folder",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed copy folder error",
        "classDescription": "class contained all basic information/functinality of a failed copy folder error"
    }
