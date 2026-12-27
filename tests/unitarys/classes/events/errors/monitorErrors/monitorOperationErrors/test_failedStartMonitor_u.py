"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorOperationErrors.failedStartMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStartMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStartMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStartMonitor
    target = MonitorTarget()
    mothers = (MonitorOperationError,)
    defaultValues = {
        "monitorAction": "start",
        "eventType": "monitorOperationError",
        "event": "failed start monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed start monitor error",
        "classDescription": "class contained all basic information/functinality of a failed start monitor error"
    }
