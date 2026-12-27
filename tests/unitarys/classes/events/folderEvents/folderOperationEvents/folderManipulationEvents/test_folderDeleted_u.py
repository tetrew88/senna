"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderOperationEvents.folderManipulationEvents.folderDeleted import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderDeleted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderDeleted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderDeleted
    target = FolderTarget()
    mothers = (FolderManipulationEvent,)
    defaultValues = {
        "destinationPath": "",
        "folderAction": "delete",
        "eventType": "folderManipulationEvent",
        "event": "folder deleted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder deleted event",
        "classDescription": "class contained all basic information/functinality of a folder deleted event"
    }
