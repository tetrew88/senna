"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileSerializationEvents.bytesFileSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileSerialized
    target = BytesFileTarget()
    mothers = (FileSerialized, BytesFileSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "bytesFileSerializationEvent",
        "event": "bytes file serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file serialized event",
        "classDescription": "class contained all basic information/functinality of a bytes file serialized event"
    }
