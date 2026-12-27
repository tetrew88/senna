"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.failedChangeMonitorPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeMonitorPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeMonitorPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeMonitorPriority
    target = MonitorTarget()
    mothers = (MonitorStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "monitorStateError",
        "event": "failed change monitor priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change monitor priority error",
        "classDescription": "class contained all basic information/functinality of a failed change monitor priority error"
    }
