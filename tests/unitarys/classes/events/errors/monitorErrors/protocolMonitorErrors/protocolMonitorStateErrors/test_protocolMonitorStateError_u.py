"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.protocolMonitorStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorStateError
    target = ProtocolMonitorTarget()
    mothers = (MonitorStateError, ProtocolMonitorError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "protocolMonitorStateError",
        "event": "protocol monitor state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor state error",
        "classDescription": "class contained all basic information/functinality of a protocol monitor state error"
    }
