"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.applicationMonitorActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorActiveError
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorActiveError, ApplicationMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "applicationMonitorStateError",
        "event": "application monitor active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of application monitor active error",
        "classDescription": "class contained all basic information/functinality of an application monitor active error"
    }
