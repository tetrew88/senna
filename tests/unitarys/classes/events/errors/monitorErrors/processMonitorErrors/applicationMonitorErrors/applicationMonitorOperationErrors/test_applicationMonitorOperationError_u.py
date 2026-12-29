"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorOperationErrors.applicationMonitorOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorOperationError
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorOperationError, ApplicationMonitorError)
    defaultValues = {
        "monitorAction": "",
        "eventType": "applicationMonitorOperationError",
        "event": "application monitor operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor operation error",
        "classDescription": "class contained all basic information/functinality of an application monitor operation error"
    }
