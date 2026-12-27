"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileLifeCycleEvents.bytesLogFileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileTimeToLiveUpdated
    target = BytesLogFileTarget()
    mothers = (BytesFileTimeToLiveUpdated, LogFileTimeToLiveUpdated, BytesLogFileLifeCycleEvent)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "bytesLogFileLifeCycleEvent",
        "event": "bytes log file time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file time to live updated event",
        "classDescription": "class contained all basic information/functinality of a bytes log file time to live updated event"
    }
