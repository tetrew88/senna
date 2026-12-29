"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorLifeCycleErrors.applicationMonitorExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorExpiredError
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorExpiredError, ApplicationMonitorLifeCycleError)
    defaultValues = {
        "eventType": "applicationMonitorLifeCycleError",
        "event": "application monitor expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of application monitor expired error",
        "classDescription": "class contained all basic information/functinality of an application monitor expired error"
    }
