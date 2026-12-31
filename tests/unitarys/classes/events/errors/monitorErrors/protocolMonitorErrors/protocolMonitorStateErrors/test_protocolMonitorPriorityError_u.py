"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.protocolMonitorPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorPriorityError
    target = ProtocolMonitorTarget()
    mothers = (MonitorPriorityError, ProtocolMonitorStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "protocolMonitorStateError",
        "event": "protocol monitor priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of protocol monitor priority error",
        "classDescription": "class contained all basic information/functinality of a protocol monitor priority error"
    }
