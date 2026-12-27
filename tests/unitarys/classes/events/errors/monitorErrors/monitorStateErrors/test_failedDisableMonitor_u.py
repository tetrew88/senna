"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.failedDisableMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableMonitor
    target = MonitorTarget()
    mothers = (MonitorStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "monitorStateError",
        "event": "failed disable monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable monitor error",
        "classDescription": "class contained all basic information/functinality of a failed disable monitor error"
    }
