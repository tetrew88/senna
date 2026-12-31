"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorSerializationErrors.failedDeserializeProtocolMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeProtocolMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeProtocolMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeProtocolMonitor
    target = ProtocolMonitorTarget()
    mothers = (FailedDeserializeMonitor, ProtocolMonitorSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "protocolMonitorSerializationError",
        "event": "failed deserialize protocol monitor",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize protocol monitor error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize protocol monitor error"
    }
