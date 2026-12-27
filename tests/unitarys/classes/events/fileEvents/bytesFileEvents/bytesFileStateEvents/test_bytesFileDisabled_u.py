"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStateEvents.bytesFileDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileDisabled
    target = BytesFileTarget()
    mothers = (FileDisabled, BytesFileStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "bytesFileStateEvent",
        "event": "bytes file disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file disabled event",
        "classDescription": "class contained all basic information/functinality of a bytes file disabled event"
    }
