"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorOperationErrors.failedStopUserMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStopUserMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStopUserMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStopUserMonitor
    target = UserMonitorTarget()
    mothers = (FailedStopMonitor, UserMonitorOperationError)
    defaultValues = {
        "monitorAction": "stop",
        "eventType": "userMonitorOperationError",
        "event": "failed stop user monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed stop user monitor error",
        "classDescription": "class contained all basic information/functinality of a failed stop user monitor error"
    }
