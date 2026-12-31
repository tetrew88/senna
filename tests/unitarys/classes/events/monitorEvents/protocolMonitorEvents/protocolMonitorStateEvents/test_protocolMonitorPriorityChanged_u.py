"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStateEvents.protocolMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorPriorityChanged
    target = ProtocolMonitorTarget()
    mothers = (MonitorPriorityChanged, ProtocolMonitorStateChanged)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "protocolMonitorStateEvent",
        "event": "protocol monitor priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor priority changed event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor priority changed event"
    }
