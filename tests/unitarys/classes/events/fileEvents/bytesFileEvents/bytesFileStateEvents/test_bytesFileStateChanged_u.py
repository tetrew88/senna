"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStateEvents.bytesFileStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileStateChanged
    target = BytesFileTarget()
    mothers = (FileStateChanged, BytesFileStateEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "bytesFileStateEvent",
        "event": "bytes file state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file state changed event",
        "classDescription": "class contained all basic information/functinality of a bytes file state changed event"
    }
