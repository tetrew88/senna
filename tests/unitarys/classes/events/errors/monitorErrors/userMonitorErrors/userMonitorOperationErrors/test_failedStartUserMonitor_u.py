"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorOperationErrors.failedStartUserMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStartUserMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStartUserMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStartUserMonitor
    target = UserMonitorTarget()
    mothers = (FailedStartMonitor, UserMonitorOperationError)
    defaultValues = {
        "monitorAction": "start",
        "eventType": "userMonitorOperationError",
        "event": "failed start user monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed start user monitor error",
        "classDescription": "class contained all basic information/functinality of a failed start user monitor error"
    }
