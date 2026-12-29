"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.failedActivateApplicationMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateApplicationMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateApplicationMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateApplicationMonitor
    target = ApplicationMonitorTarget()
    mothers = (FailedActivateProcessMonitor, ApplicationMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "applicationMonitorStateError",
        "event": "failed activate application monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate application monitor error",
        "classDescription": "class contained all basic information/functinality of a failed activate application monitor error"
    }
