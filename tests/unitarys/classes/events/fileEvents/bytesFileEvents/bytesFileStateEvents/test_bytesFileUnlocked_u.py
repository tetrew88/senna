"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStateEvents.bytesFileUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileUnlocked
    target = BytesFileTarget()
    mothers = (FileUnlocked, BytesFileStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "bytesFileStateEvent",
        "event": "bytes file unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file unlocked event",
        "classDescription": "class contained all basic information/functinality of a bytes file unlocked event"
    }
