"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileLifeCycleEvents.bytesFileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileLifeCycleEvent
    target = BytesFileTarget()
    mothers = (FileLifeCycleEvent, BytesFileEvent)
    defaultValues = {
        "eventType": "bytesFileLifeCycleEvent",
        "event": "bytes file life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file life cycle event",
        "classDescription": "class contained all basic information/functinality of a bytes file life cycle event"
    }
