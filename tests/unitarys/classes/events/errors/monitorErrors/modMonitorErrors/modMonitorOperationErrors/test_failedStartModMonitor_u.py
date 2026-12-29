"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorOperationErrors.failedStartModMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStartModMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStartModMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStartModMonitor
    target = ModMonitorTarget()
    mothers = (FailedStartMonitor, ModMonitorOperationError)
    defaultValues = {
        "monitorAction": "start",
        "eventType": "modMonitorOperationError",
        "event": "failed start mod monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed start mod monitor error",
        "classDescription": "class contained all basic information/functinality of a failed start mod monitor error"
    }
