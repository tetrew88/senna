"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorSerializationErrors.failedSerializeProtocolMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeProtocolMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeProtocolMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeProtocolMonitor
    target = ProtocolMonitorTarget()
    mothers = (FailedSerializeMonitor, ProtocolMonitorSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "protocolMonitorSerializationError",
        "event": "failed serialize protocol monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize protocol monitor error",
        "classDescription": "class contained all basic information/functinality of a failed serialize protocol monitor error"
    }
