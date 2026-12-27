"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderOperationEvents.folderManipulationEvents.folderManipulationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderManipulationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderManipulationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderManipulationEvent
    target = FolderTarget()
    mothers = (FolderOperationEvent,)
    defaultValues = {
        "destinationPath": "",
        "folderAction": "",
        "eventType": "folderManipulationEvent",
        "event": "folder manipulation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder manipulation event",
        "classDescription": "class contained all basic information/functinality of a folder manipulation event"
    }
