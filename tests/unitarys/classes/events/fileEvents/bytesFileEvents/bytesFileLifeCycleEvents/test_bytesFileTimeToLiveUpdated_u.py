"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileLifeCycleEvents.bytesFileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileTimeToLiveUpdated
    target = BytesFileTarget()
    mothers = (FileTimeToLiveUpdated, BytesFileLifeCycleEvent)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "bytesFileLifeCycleEvent",
        "event": "bytes file time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file time to live updated event",
        "classDescription": "class contained all basic information/functinality of a bytes file time to live updated event"
    }
