"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderMetadataEvents.folderMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderMetadataEvent
    target = FolderTarget()
    mothers = (ClassMetadataEvent, FolderEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "folderMetadataEvent",
        "event": "folder metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder metadata event",
        "classDescription": "class contained all basic information/functinality of a folder metadata event"
    }
