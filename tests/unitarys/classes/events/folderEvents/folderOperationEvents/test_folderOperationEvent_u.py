"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderOperationEvents.folderOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderOperationEvent
    target = FolderTarget()
    mothers = (FolderEvent,)
    defaultValues = {
        "folderAction": "",
        "eventType": "folderOperationEvent",
        "event": "folder operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder operation event",
        "classDescription": "class contained all basic information/functinality of all folder operation event of the core"
    }
