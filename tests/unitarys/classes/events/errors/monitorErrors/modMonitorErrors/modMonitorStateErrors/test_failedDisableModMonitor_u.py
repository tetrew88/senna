"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.failedDisableModMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableModMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableModMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableModMonitor
    target = ModMonitorTarget()
    mothers = (FailedDisableMonitor, ModMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "modMonitorStateError",
        "event": "failed disable mod monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable mod monitor error",
        "classDescription": "class contained all basic information/functinality of a failed disable mod monitor error"
    }
