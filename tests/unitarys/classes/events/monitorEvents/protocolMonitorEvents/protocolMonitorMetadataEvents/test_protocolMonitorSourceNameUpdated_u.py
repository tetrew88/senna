"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorMetadataEvents.protocolMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorSourceNameUpdated
    target = ProtocolMonitorTarget()
    mothers = (MonitorSourceNameUpdated, ProtocolMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "protocolMonitorMetadataEvent",
        "event": "protocol monitor source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor source name updated event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor source name updated event"
    }
