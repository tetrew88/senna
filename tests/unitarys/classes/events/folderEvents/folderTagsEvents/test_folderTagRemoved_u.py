"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderTagsEvents.folderTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderTagRemoved
    target = FolderTarget()
    mothers = (FolderTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "folderTagsEvent",
        "event": "folder tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder tag removed event",
        "classDescription": "class contained all basic information/functinality of a folder tag removed event"
    }
