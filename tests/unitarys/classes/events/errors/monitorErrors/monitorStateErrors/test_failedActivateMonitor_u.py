"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.failedActivateMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateMonitor
    target = MonitorTarget()
    mothers = (MonitorStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "monitorStateError",
        "event": "failed activate monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate monitor error",
        "classDescription": "class contained all basic information/functinality of a failed activate monitor error"
    }
