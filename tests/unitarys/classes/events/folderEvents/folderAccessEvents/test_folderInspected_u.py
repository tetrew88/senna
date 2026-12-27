"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderAccessEvents.folderInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderInspected
    target = FolderTarget()
    mothers = (FolderAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "folderAccessEvent",
        "event": "folder inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder inspected event",
        "classDescription": "class contained all basic information/functinality of a folder inspected event"
    }
