"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorOperationErrors.failedCheckApplications import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckApplications_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckApplications

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckApplications
    target = ApplicationMonitorTarget()
    mothers = (FailedCheckProcesses, ApplicationMonitorOperationError)
    defaultValues = {
        "monitorAction": "check",
        "eventType": "applicationMonitorOperationError",
        "event": "failed check applications",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check applications error",
        "classDescription": "class contained all basic information/functinality of a failed check applications error"
    }
