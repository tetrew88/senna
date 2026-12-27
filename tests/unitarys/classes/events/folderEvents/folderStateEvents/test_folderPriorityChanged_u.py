"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStateEvents.folderPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderPriorityChanged
    target = FolderTarget()
    mothers = (FolderStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "folderStateEvent",
        "event": "folder priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder priority changed event",
        "classDescription": "class contained all basic information/functinality of a folder priority changed event"
    }
