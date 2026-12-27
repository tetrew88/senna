"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStateEvents.folderConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderConformityChecked
    target = FolderTarget()
    mothers = (FolderStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "folderStateEvent",
        "event": "folder conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder conformity checked event",
        "classDescription": "class contained all basic information/functinality of a folder conformity checked event"
    }
