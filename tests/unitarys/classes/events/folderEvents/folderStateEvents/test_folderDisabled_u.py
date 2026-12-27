"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStateEvents.folderDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderDisabled
    target = FolderTarget()
    mothers = (FolderStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "folderStateEvent",
        "event": "folder disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder disabled event",
        "classDescription": "class contained all basic information/functinality of a folder disabled event"
    }
