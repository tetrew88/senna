"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorMetadataEvents.protocolMonitorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorDescriptionUpdated
    target = ProtocolMonitorTarget()
    mothers = (MonitorDescriptionUpdated, ProtocolMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "protocolMonitorMetadataEvent",
        "event": "protocol monitor description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor description updated event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor description updated event"
    }
