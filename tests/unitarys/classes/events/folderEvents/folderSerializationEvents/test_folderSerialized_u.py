"""extra import"""
import unittest

"""core imports"""
from classes.events.folderEvents.folderSerializationEvents.folderSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderSerialized
    target = FolderTarget()
    mothers = (FolderSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "folderSerializationEvent",
        "event": "folder serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder serialized event",
        "classDescription": "class contained all basic information/functinality of a folder serialized event"
    }
