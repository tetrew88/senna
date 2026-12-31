"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorMetadataEvents.protocolMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorExtraDataUpdated
    target = ProtocolMonitorTarget()
    mothers = (MonitorExtraDataUpdated, ProtocolMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "protocolMonitorMetadataEvent",
        "event": "protocol monitor extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor extra data updated event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor extra data updated event"
    }
