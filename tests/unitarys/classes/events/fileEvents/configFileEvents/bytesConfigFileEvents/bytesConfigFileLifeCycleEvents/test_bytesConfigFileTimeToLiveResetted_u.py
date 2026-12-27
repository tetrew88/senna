"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileLifeCycleEvents.bytesConfigFileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileTimeToLiveResetted
    target = BytesConfigFileTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (BytesFileTimeToLiveResetted, ConfigFileTimeToLiveResetted, BytesConfigFileTimeToLiveUpdated)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "bytesConfigFileLifeCycleEvent",
        "event": "bytes config file time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a bytes config file time to live resetted event"
    }
