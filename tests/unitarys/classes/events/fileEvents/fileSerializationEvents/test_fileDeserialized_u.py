"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileSerializationEvents.fileDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileDeserialized
    target = FileTarget()
    mothers = (FileSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "fileSerializationEvent",
        "event": "file deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file deserialized event",
        "classDescription": "class contained all basic information/functinality of a file deserialized event"
    }
