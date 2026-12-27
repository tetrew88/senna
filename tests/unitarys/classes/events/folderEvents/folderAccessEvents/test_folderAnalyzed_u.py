"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderAccessEvents.folderAnalyzed import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderAnalyzed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderAnalyzed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderAnalyzed
    target = FolderTarget()
    mothers = (FolderAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "analyze",
        "eventType": "folderAccessEvent",
        "event": "folder analyzed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder analyzed event",
        "classDescription": "class contained all basic information/functinality of a folder analyzed event"
    }
