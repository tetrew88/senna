"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.applicationMonitorLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorLockedError
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorLockedError, ApplicationMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "applicationMonitorStateError",
        "event": "application monitor locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of application monitor locked error",
        "classDescription": "class contained all basic information/functinality of an application monitor locked error"
    }
