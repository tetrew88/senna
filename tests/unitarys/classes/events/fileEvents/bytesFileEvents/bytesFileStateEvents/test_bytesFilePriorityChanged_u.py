"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStateEvents.bytesFilePriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFilePriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFilePriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFilePriorityChanged
    target = BytesFileTarget()
    mothers = (FilePriorityChanged, BytesFileStateChanged)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "bytesFileStateEvent",
        "event": "bytes file priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file priority changed event",
        "classDescription": "class contained all basic information/functinality of a bytes file priority changed event"
    }
