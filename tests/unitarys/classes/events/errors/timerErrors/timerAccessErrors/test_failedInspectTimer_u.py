"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerAccessErrors.failedInspectTimer import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectTimer_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectTimer

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectTimer
    target = TimerTarget()
    mothers = (TimerAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "timerAccessError",
        "event": "failed inspect timer",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect timer error",
        "classDescription": "class contained all basic information/functinality of a failed inspect timer error"
    }
