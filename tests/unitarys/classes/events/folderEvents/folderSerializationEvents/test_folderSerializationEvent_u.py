"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderSerializationEvents.folderSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderSerializationEvent
    target = FolderTarget()
    mothers = (ClassSerializationEvent, FolderEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "folderSerializationEvent",
        "event": "folder serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder serialization event",
        "classDescription": "class contained all basic information/functinality of a folder serialization event"
    }
