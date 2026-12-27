"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileLifeCycleEvents.bytesLogFileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileTimeToLiveResetted
    target = BytesLogFileTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (BytesFileTimeToLiveResetted, LogFileTimeToLiveResetted, BytesLogFileTimeToLiveUpdated)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "bytesLogFileLifeCycleEvent",
        "event": "bytes log file time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a bytes log file time to live resetted event"
    }
