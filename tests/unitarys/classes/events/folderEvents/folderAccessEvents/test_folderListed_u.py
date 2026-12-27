"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderAccessEvents.folderListed import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderListed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderListed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderListed
    target = FolderTarget()
    mothers = (FolderAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "list",
        "eventType": "folderAccessEvent",
        "event": "folder listed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder listed event",
        "classDescription": "class contained all basic information/functinality of a folder listed event"
    }
