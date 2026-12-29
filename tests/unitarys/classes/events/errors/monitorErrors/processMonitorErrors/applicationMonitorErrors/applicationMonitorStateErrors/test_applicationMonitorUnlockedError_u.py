"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.applicationMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorUnlockedError
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorUnlockedError, ApplicationMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "applicationMonitorStateError",
        "event": "application monitor unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of application monitor unlocked error",
        "classDescription": "class contained all basic information/functinality of an application monitor unlocked error"
    }
