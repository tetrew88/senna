"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.failedChangeModMonitorPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeModMonitorPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeModMonitorPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeModMonitorPriority
    target = ModMonitorTarget()
    mothers = (FailedChangeMonitorPriority, ModMonitorStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "modMonitorStateError",
        "event": "failed change mod monitor priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change mod monitor priority error",
        "classDescription": "class contained all basic information/functinality of a failed change mod monitor priority error"
    }
