"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorOperationErrors.failedCheckEvents import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckEvents_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEvents

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckEvents
    target = EventMonitorTarget()
    mothers = (FailedExecuteMonitorCheck, EventMonitorOperationError)
    defaultValues = {
        "monitorAction": "check",
        "eventType": "eventMonitorOperationError",
        "event": "failed check events",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check events error",
        "classDescription": "class contained all basic information/functinality of a failed check events error"
    }
