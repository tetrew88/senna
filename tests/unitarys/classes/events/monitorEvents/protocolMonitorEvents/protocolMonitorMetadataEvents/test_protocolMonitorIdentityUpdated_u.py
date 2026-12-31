"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorMetadataEvents.protocolMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorIdentityUpdated
    target = ProtocolMonitorTarget()
    mothers = (MonitorIdentityUpdated, ProtocolMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "protocolMonitorMetadataEvent",
        "event": "protocol monitor identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor identity updated event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor identity updated event"
    }
