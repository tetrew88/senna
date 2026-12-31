"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStateEvents.protocolMonitorStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorStateEvent
    target = ProtocolMonitorTarget()
    mothers = (MonitorStateEvent, ProtocolMonitorEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "protocolMonitorStateEvent",
        "event": "protocol monitor state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor state event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor state event"
    }
