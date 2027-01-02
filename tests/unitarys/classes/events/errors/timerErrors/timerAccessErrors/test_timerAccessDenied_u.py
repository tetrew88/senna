"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerAccessErrors.timerAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerAccessDenied
    target = TimerTarget()
    mothers = (TimerAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "timerAccessError",
        "event": "timer access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of timer access denied error",
        "classDescription": "class contained all basic information/functinality of a timer access denied error"
    }
