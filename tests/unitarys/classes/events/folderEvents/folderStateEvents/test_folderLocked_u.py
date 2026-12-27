"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStateEvents.folderLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderLocked
    target = FolderTarget()
    mothers = (FolderStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "folderStateEvent",
        "event": "folder locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder locked event",
        "classDescription": "class contained all basic information/functinality of a folder locked event"
    }
