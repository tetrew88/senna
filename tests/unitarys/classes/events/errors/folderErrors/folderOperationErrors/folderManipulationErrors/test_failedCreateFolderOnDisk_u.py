"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderOperationErrors.folderManipulationErrors.failedCreateFolderOnDisk import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateFolderOnDisk_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateFolderOnDisk

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateFolderOnDisk
    target = FolderTarget()
    mothers = (FolderManipulationError,)
    defaultValues = {
        "destinationPath": "",
        "folderAction": "create",
        "eventType": "folderManipulationError",
        "event": "failed create folder on disk",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create folder on disk error",
        "classDescription": "class contained all basic information/functinality of a failed create folder on disk error"
    }
