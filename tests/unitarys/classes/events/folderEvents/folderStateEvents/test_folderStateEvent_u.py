"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStateEvents.folderStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderStateEvent
    target = FolderTarget()
    mothers = (ClassStateEvent, FolderEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "folderStateEvent",
        "event": "folder state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder state event",
        "classDescription": "class contained all basic information/functinality of a folder state event"
    }
