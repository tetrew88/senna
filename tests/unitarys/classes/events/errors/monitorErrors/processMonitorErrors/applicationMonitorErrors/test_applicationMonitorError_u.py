"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorError import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorError
    target = ApplicationMonitorTarget()
    mothers = (ApplicationMonitorEvent, ProcessMonitorError)
    defaultValues = {
        "eventType": "applicationMonitorError",
        "event": "application monitor error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor error",
        "classDescription": "class contained all basic information/functinality of all application monitor error of the core"
    }
