"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileLifeCycleEvents.bytesConfigFileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileTimeToLiveUpdated
    target = BytesConfigFileTarget()
    mothers = (BytesFileTimeToLiveUpdated, ConfigFileTimeToLiveUpdated, BytesConfigFileLifeCycleEvent)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "bytesConfigFileLifeCycleEvent",
        "event": "bytes config file time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file time to live updated event",
        "classDescription": "class contained all basic information/functinality of a bytes config file time to live updated event"
    }
