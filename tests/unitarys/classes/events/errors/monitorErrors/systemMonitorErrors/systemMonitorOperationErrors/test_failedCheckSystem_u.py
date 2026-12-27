"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorOperationErrors.failedCheckSystem import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckSystem_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSystem

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckSystem
    target = SystemMonitorTarget()
    mothers = (FailedExecuteMonitorCheck, SystemMonitorOperationError)
    defaultValues = {
        "monitorAction": "check",
        "eventType": "systemMonitorOperationError",
        "event": "failed check system",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check system error",
        "classDescription": "class contained all basic information/functinality of a failed check system error"
    }
