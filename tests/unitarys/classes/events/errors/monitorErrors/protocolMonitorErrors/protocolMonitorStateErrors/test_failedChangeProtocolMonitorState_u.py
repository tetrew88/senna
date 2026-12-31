"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.failedChangeProtocolMonitorState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeProtocolMonitorState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeProtocolMonitorState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeProtocolMonitorState
    target = ProtocolMonitorTarget()
    mothers = (FailedChangeMonitorState, ProtocolMonitorStateError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "protocolMonitorStateError",
        "event": "failed change protocol monitor state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change protocol monitor state error",
        "classDescription": "class contained all basic information/functinality of a failed change protocol monitor state error"
    }
