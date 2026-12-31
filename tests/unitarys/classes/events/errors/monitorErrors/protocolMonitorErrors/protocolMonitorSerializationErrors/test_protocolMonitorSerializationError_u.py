"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorSerializationErrors.protocolMonitorSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorSerializationError
    target = ProtocolMonitorTarget()
    mothers = (MonitorSerializationError, ProtocolMonitorError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "protocolMonitorSerializationError",
        "event": "protocol monitor serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of protocol monitor serialization error",
        "classDescription": "class contained all basic information/functinality of a protocol monitor serialization error"
    }
