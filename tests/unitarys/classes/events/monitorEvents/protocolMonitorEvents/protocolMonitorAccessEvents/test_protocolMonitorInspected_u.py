"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorAccessEvents.protocolMonitorInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorInspected
    target = ProtocolMonitorTarget()
    mothers = (MonitorInspected, ProtocolMonitorAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "protocolMonitorAccessEvent",
        "event": "protocol monitor inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor inspected event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor inspected event"
    }
