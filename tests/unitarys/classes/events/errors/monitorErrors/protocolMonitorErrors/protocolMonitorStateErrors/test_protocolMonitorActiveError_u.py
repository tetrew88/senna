"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.protocolMonitorActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorActiveError
    target = ProtocolMonitorTarget()
    mothers = (MonitorActiveError, ProtocolMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "protocolMonitorStateError",
        "event": "protocol monitor active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of protocol monitor active error",
        "classDescription": "class contained all basic information/functinality of a protocol monitor active error"
    }
