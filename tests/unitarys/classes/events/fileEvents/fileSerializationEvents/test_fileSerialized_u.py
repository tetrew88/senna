"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileSerializationEvents.fileSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileSerialized
    target = FileTarget()
    mothers = (FileSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "fileSerializationEvent",
        "event": "file serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file serialized event",
        "classDescription": "class contained all basic information/functinality of a file serialized event"
    }
