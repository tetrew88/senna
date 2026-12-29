"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.applicationMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorReadOnlyError
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorReadOnlyError, ApplicationMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "applicationMonitorStateError",
        "event": "application monitor read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of application monitor read only error",
        "classDescription": "class contained all basic information/functinality of an application monitor read only error"
    }
