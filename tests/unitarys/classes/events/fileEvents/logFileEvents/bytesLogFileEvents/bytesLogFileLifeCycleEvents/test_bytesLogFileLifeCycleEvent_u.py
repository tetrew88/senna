"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileLifeCycleEvents.bytesLogFileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileLifeCycleEvent
    target = BytesLogFileTarget()
    mothers = (BytesFileLifeCycleEvent, LogFileLifeCycleEvent, BytesLogFileEvent)
    defaultValues = {
        "eventType": "bytesLogFileLifeCycleEvent",
        "event": "bytes log file life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file life cycle event",
        "classDescription": "class contained all basic information/functinality of a bytes log file life cycle event"
    }
