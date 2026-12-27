"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStateEvents.bytesFileStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileStateEvent
    target = BytesFileTarget()
    mothers = (FileStateEvent, BytesFileEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "bytesFileStateEvent",
        "event": "bytes file state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file state event",
        "classDescription": "class contained all basic information/functinality of a bytes file state event"
    }
