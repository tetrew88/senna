"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorMetadataEvents.protocolMonitorMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorMetadataEvent
    target = ProtocolMonitorTarget()
    mothers = (MonitorMetadataEvent, ProtocolMonitorEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "protocolMonitorMetadataEvent",
        "event": "protocol monitor metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor metadata event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor metadata event"
    }
