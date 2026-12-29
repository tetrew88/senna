"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorOperationErrors.failedStartApplicationMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStartApplicationMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStartApplicationMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStartApplicationMonitor
    target = ApplicationMonitorTarget()
    mothers = (FailedStartProcessMonitor, ApplicationMonitorOperationError)
    defaultValues = {
        "monitorAction": "start",
        "eventType": "applicationMonitorOperationError",
        "event": "failed start application monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed start application monitor error",
        "classDescription": "class contained all basic information/functinality of a failed start application monitor error"
    }
