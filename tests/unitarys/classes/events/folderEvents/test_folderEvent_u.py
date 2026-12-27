"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderEvent
    target = FolderTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "folderEvent",
        "event": "folder event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder event",
        "classDescription": "class contained all basic information/functinality of all folder event of the core"
    }
