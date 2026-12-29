"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.failedChangeApplicationMonitorPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeApplicationMonitorPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeApplicationMonitorPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeApplicationMonitorPriority
    target = ApplicationMonitorTarget()
    mothers = (FailedChangeProcessMonitorPriority, ApplicationMonitorStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "applicationMonitorStateError",
        "event": "failed change application monitor priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change application monitor priority error",
        "classDescription": "class contained all basic information/functinality of a failed change application monitor priority error"
    }
