"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorOperationErrors.failedStopMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStopMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStopMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStopMonitor
    target = MonitorTarget()
    mothers = (MonitorOperationError,)
    defaultValues = {
        "monitorAction": "stop",
        "eventType": "monitorOperationError",
        "event": "failed stop monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed stop monitor error",
        "classDescription": "class contained all basic information/functinality of a failed stop monitor error"
    }
