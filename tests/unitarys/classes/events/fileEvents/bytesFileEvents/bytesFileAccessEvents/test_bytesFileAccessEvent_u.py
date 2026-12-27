"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileAccessEvents.bytesFileAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileAccessEvent
    target = BytesFileTarget()
    mothers = (FileAccessEvent, BytesFileEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "bytesFileAccessEvent",
        "event": "bytes file access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file access event",
        "classDescription": "class contained all basic information/functinality of a bytes file access event"
    }
