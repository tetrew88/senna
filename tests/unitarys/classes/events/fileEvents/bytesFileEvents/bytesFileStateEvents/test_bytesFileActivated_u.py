"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStateEvents.bytesFileActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileActivated
    target = BytesFileTarget()
    mothers = (FileActivated, BytesFileStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "bytesFileStateEvent",
        "event": "bytes file activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file activated event",
        "classDescription": "class contained all basic information/functinality of a bytes file activated event"
    }
