"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderLifeCycleEvents.folderLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderLifeCycleEvent
    target = FolderTarget()
    mothers = (ClassLifeCycleEvent, FolderEvent)
    defaultValues = {
        "eventType": "folderLifeCycleEvent",
        "event": "folder life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder life cycle event",
        "classDescription": "class contained all basic information/functinality of a folder life cycle event"
    }
