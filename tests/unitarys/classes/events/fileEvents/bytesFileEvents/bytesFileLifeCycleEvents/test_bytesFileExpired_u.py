"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileLifeCycleEvents.bytesFileExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileExpired
    target = BytesFileTarget()
    mothers = (FileExpired, BytesFileLifeCycleEvent)
    defaultValues = {
        "eventType": "bytesFileLifeCycleEvent",
        "event": "bytes file expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file expired event",
        "classDescription": "class contained all basic information/functinality of a bytes file expired event"
    }
