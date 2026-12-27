"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderTagsEvents.folderTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderTagsEvent
    target = FolderTarget()
    mothers = (ClassTagsEvent, FolderEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "folderTagsEvent",
        "event": "folder tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder tags event",
        "classDescription": "class contained all basic information/functinality of a folder tags event"
    }
