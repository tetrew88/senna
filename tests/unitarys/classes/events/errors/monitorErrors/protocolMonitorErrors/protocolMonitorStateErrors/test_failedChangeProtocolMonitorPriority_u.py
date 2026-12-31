"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.failedChangeProtocolMonitorPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeProtocolMonitorPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeProtocolMonitorPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeProtocolMonitorPriority
    target = ProtocolMonitorTarget()
    mothers = (FailedChangeMonitorPriority, ProtocolMonitorStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "protocolMonitorStateError",
        "event": "failed change protocol monitor priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change protocol monitor priority error",
        "classDescription": "class contained all basic information/functinality of a failed change protocol monitor priority error"
    }
