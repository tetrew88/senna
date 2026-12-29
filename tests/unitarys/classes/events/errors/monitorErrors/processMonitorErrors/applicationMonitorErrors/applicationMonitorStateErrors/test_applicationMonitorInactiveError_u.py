"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.applicationMonitorInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorInactiveError
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorInactiveError, ApplicationMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "applicationMonitorStateError",
        "event": "application monitor inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of application monitor inactive error",
        "classDescription": "class contained all basic information/functinality of an application monitor inactive error"
    }
