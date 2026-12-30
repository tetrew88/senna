"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceLifeCycleEvents.protocolDeviceTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceTimeToLiveUpdated
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "protocolDeviceLifeCycleEvent",
        "event": "protocol device time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device time to live updated event",
        "classDescription": "class contained all basic information/functinality of a protocol device time to live updated event"
    }