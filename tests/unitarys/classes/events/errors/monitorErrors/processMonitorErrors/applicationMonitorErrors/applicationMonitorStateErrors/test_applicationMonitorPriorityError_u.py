"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.applicationMonitorPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorPriorityError
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorPriorityError, ApplicationMonitorStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "applicationMonitorStateError",
        "event": "application monitor priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of application monitor priority error",
        "classDescription": "class contained all basic information/functinality of an application monitor priority error"
    }
