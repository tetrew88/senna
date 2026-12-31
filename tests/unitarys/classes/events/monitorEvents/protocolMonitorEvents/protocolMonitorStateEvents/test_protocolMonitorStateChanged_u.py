"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStateEvents.protocolMonitorStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorStateChanged
    target = ProtocolMonitorTarget()
    mothers = (MonitorStateChanged, ProtocolMonitorStateEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "protocolMonitorStateEvent",
        "event": "protocol monitor state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor state changed event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor state changed event"
    }
