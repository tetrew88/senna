"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderLifeCycleEvents.folderInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderInitialized
    target = FolderTarget()
    mothers = (FolderLifeCycleEvent,)
    defaultValues = {
        "eventType": "folderLifeCycleEvent",
        "event": "folder initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder initialized event",
        "classDescription": "class contained all basic information/functinality of a folder initialized event"
    }
