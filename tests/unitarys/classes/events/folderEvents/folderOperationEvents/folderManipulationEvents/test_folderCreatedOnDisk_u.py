"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderOperationEvents.folderManipulationEvents.folderCreatedOnDisk import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderCreatedOnDisk_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderCreatedOnDisk

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderCreatedOnDisk
    target = FolderTarget()
    mothers = (FolderManipulationEvent,)
    defaultValues = {
        "destinationPath": "",
        "folderAction": "create",
        "eventType": "folderManipulationEvent",
        "event": "folder created on disk",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder created on disk event",
        "classDescription": "class contained all basic information/functinality of a folder created on disk event"
    }
