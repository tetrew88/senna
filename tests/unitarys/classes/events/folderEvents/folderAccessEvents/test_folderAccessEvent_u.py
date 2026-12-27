"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderAccessEvents.folderAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderAccessEvent
    target = FolderTarget()
    mothers = (ClassAccessEvent, FolderEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "list",
        "eventType": "folderAccessEvent",
        "event": "folder access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder access event",
        "classDescription": "class contained all basic information/functinality of a folder access event"
    }
