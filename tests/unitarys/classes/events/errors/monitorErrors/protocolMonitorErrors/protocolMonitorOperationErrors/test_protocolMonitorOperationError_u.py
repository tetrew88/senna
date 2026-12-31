"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorOperationErrors.protocolMonitorOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorOperationError
    target = ProtocolMonitorTarget()
    mothers = (MonitorOperationError, ProtocolMonitorError)
    defaultValues = {
        "monitorAction": "",
        "eventType": "protocolMonitorOperationError",
        "event": "protocol monitor operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor operation error",
        "classDescription": "class contained all basic information/functinality of a protocol monitor operation error"
    }
