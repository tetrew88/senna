"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.failedActivateModMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateModMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateModMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateModMonitor
    target = ModMonitorTarget()
    mothers = (FailedActivateMonitor, ModMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "modMonitorStateError",
        "event": "failed activate mod monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate mod monitor error",
        "classDescription": "class contained all basic information/functinality of a failed activate mod monitor error"
    }
