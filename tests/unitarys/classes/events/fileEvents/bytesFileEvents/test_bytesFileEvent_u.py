"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileEvent
    target = BytesFileTarget()
    mothers = (FileEvent,)
    defaultValues = {
        "eventType": "bytesFileEvent",
        "event": "bytes file event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file event",
        "classDescription": "class contained all basic information/functinality of all bytes file event of the core"
    }
