"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.applicationMonitorStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorStateError
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorStateError, ApplicationMonitorError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "applicationMonitorStateError",
        "event": "application monitor state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor state error",
        "classDescription": "class contained all basic information/functinality of an application monitor state error"
    }
