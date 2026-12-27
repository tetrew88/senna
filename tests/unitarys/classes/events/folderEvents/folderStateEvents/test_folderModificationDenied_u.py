"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderStateEvents.folderModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderModificationDenied
    target = FolderTarget()
    mothers = (FolderStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "folderStateEvent",
        "event": "folder modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of folder modification denied event",
        "classDescription": "class contained all basic information/functinality of a folder modification denied event"
    }
