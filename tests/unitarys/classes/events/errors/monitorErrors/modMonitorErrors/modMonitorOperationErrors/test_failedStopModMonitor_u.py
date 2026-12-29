"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorOperationErrors.failedStopModMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStopModMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStopModMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStopModMonitor
    target = ModMonitorTarget()
    mothers = (FailedStopMonitor, ModMonitorOperationError)
    defaultValues = {
        "monitorAction": "stop",
        "eventType": "modMonitorOperationError",
        "event": "failed stop mod monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed stop mod monitor error",
        "classDescription": "class contained all basic information/functinality of a failed stop mod monitor error"
    }
