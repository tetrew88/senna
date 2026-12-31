"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorAccessEvents.protocolMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorAccessEvent
    target = ProtocolMonitorTarget()
    mothers = (MonitorAccessEvent, ProtocolMonitorEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "protocolMonitorAccessEvent",
        "event": "protocol monitor access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor access event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor access event"
    }
