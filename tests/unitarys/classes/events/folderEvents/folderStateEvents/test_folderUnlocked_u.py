"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStateEvents.folderUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderUnlocked
    target = FolderTarget()
    mothers = (FolderStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "folderStateEvent",
        "event": "folder unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder unlocked event",
        "classDescription": "class contained all basic information/functinality of a folder unlocked event"
    }
