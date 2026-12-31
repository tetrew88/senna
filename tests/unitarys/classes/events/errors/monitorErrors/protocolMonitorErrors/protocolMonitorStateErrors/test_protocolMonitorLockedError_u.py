"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.protocolMonitorLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorLockedError
    target = ProtocolMonitorTarget()
    mothers = (MonitorLockedError, ProtocolMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "protocolMonitorStateError",
        "event": "protocol monitor locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of protocol monitor locked error",
        "classDescription": "class contained all basic information/functinality of a protocol monitor locked error"
    }
