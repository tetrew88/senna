"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStateEvents.folderActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderActivated
    target = FolderTarget()
    mothers = (FolderStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "folderStateEvent",
        "event": "folder activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder activated event",
        "classDescription": "class contained all basic information/functinality of a folder activated event"
    }
