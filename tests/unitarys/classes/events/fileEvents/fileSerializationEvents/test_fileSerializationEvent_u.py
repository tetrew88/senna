"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileSerializationEvents.fileSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileSerializationEvent
    target = FileTarget()
    mothers = (ClassSerializationEvent, FileEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "fileSerializationEvent",
        "event": "file serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file serialization event",
        "classDescription": "class contained all basic information/functinality of a file serialization event"
    }
