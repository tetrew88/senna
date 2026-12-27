"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderSerializationEvents.folderDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderDeserialized
    target = FolderTarget()
    mothers = (FolderSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "folderSerializationEvent",
        "event": "folder deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder deserialized event",
        "classDescription": "class contained all basic information/functinality of a folder deserialized event"
    }
