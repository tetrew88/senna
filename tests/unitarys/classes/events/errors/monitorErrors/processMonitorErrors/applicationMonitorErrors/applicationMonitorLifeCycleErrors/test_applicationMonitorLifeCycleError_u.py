"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorLifeCycleErrors.applicationMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorLifeCycleError
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorLifeCycleError, ApplicationMonitorError)
    defaultValues = {
        "eventType": "applicationMonitorLifeCycleError",
        "event": "application monitor life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of application monitor life cycle error",
        "classDescription": "class contained all basic information/functinality of an application monitor life cycle error"
    }
