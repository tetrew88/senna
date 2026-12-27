"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderOperationEvents.folderManipulationEvents.folderMoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderMoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderMoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderMoved
    target = FolderTarget()
    mothers = (FolderManipulationEvent,)
    defaultValues = {
        "destinationPath": "",
        "folderAction": "move",
        "eventType": "folderManipulationEvent",
        "event": "folder moved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder moved event",
        "classDescription": "class contained all basic information/functinality of a folder moved event"
    }
