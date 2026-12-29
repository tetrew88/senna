"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.failedDisableApplicationMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableApplicationMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableApplicationMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableApplicationMonitor
    target = ApplicationMonitorTarget()
    mothers = (FailedDisableProcessMonitor, ApplicationMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "applicationMonitorStateError",
        "event": "failed disable application monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable application monitor error",
        "classDescription": "class contained all basic information/functinality of a failed disable application monitor error"
    }
