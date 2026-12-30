"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceLifeCycleEvents.protocolDeviceTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceTimeToLiveResetted
    target = ProtocolDeviceTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (ProtocolDeviceTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "protocolDeviceLifeCycleEvent",
        "event": "protocol device time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a protocol device time to live resetted event"
    }