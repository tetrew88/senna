"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.protocolMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorUnlockedError
    target = ProtocolMonitorTarget()
    mothers = (MonitorUnlockedError, ProtocolMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "protocolMonitorStateError",
        "event": "protocol monitor unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of protocol monitor unlocked error",
        "classDescription": "class contained all basic information/functinality of a protocol monitor unlocked error"
    }
