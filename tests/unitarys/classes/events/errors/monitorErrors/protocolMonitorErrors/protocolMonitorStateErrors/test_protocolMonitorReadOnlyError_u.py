"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.protocolMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorReadOnlyError
    target = ProtocolMonitorTarget()
    mothers = (MonitorReadOnlyError, ProtocolMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "protocolMonitorStateError",
        "event": "protocol monitor read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of protocol monitor read only error",
        "classDescription": "class contained all basic information/functinality of a protocol monitor read only error"
    }
