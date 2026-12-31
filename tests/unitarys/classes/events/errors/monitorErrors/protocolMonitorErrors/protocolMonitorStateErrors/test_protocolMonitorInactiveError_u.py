"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.protocolMonitorInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorInactiveError
    target = ProtocolMonitorTarget()
    mothers = (MonitorInactiveError, ProtocolMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "protocolMonitorStateError",
        "event": "protocol monitor inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of protocol monitor inactive error",
        "classDescription": "class contained all basic information/functinality of a protocol monitor inactive error"
    }
