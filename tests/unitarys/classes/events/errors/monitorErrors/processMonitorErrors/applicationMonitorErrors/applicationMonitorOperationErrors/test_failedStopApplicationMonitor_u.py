"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorOperationErrors.failedStopApplicationMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStopApplicationMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStopApplicationMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStopApplicationMonitor
    target = ApplicationMonitorTarget()
    mothers = (FailedStopProcessMonitor, ApplicationMonitorOperationError)
    defaultValues = {
        "monitorAction": "stop",
        "eventType": "applicationMonitorOperationError",
        "event": "failed stop application monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed stop application monitor error",
        "classDescription": "class contained all basic information/functinality of a failed stop application monitor error"
    }
