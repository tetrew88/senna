"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.failedChangeEventMonitorPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeEventMonitorPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeEventMonitorPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeEventMonitorPriority
    target = EventMonitorTarget()
    mothers = (FailedChangeMonitorPriority, EventMonitorStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "eventMonitorStateError",
        "event": "failed change event monitor priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change event monitor priority error",
        "classDescription": "class contained all basic information/functinality of a failed change event monitor priority error"
    }
