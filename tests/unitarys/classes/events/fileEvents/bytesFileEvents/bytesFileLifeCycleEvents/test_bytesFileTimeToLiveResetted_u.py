"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileLifeCycleEvents.bytesFileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileTimeToLiveResetted
    target = BytesFileTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (FileTimeToLiveResetted, BytesFileTimeToLiveUpdated)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "bytesFileLifeCycleEvent",
        "event": "bytes file time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a bytes file time to live resetted event"
    }
