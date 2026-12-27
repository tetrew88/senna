"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStateEvents.folderStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderStateChanged
    target = FolderTarget()
    mothers = (FolderStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "folderStateEvent",
        "event": "folder state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder state changed event",
        "classDescription": "class contained all basic information/functinality of a folder state changed event"
    }
