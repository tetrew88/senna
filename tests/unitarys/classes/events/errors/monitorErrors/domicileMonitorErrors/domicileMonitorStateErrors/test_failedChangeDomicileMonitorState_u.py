"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.failedChangeDomicileMonitorState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeDomicileMonitorState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeDomicileMonitorState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeDomicileMonitorState
    target = DomicileMonitorTarget()
    mothers = (FailedChangeMonitorState, DomicileMonitorStateError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "domicileMonitorStateError",
        "event": "failed change domicile monitor state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change domicile monitor state error",
        "classDescription": "class contained all basic information/functinality of a failed change domicile monitor state error"
    }