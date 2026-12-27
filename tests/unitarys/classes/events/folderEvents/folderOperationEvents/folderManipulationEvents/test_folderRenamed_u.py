"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderOperationEvents.folderManipulationEvents.folderRenamed import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderRenamed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderRenamed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderRenamed
    target = FolderTarget()
    mothers = (FolderManipulationEvent,)
    defaultValues = {
        "destinationPath": "",
        "folderAction": "rename",
        "eventType": "folderManipulationEvent",
        "event": "folder renamed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder renamed event",
        "classDescription": "class contained all basic information/functinality of a folder renamed event"
    }
