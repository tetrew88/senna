"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorMetadataErrors.protocolMonitorMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorMetadataError
    target = ProtocolMonitorTarget()
    mothers = (MonitorMetadataError, ProtocolMonitorError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "protocolMonitorMetadataError",
        "event": "protocol monitor metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of protocol monitor metadata error",
        "classDescription": "class contained all basic information/functinality of a protocol monitor metadata error"
    }
