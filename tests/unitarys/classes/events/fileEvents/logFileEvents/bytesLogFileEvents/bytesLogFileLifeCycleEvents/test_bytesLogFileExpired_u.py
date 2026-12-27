"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileLifeCycleEvents.bytesLogFileExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileExpired
    target = BytesLogFileTarget()
    mothers = (BytesFileExpired, LogFileExpired, BytesLogFileLifeCycleEvent)
    defaultValues = {
        "eventType": "bytesLogFileLifeCycleEvent",
        "event": "bytes log file expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file expired event",
        "classDescription": "class contained all basic information/functinality of a bytes log file expired event"
    }
