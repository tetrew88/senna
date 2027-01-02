"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerAccessErrors.timerAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerAccessError
    target = TimerTarget()
    mothers = (ClassAccessError, TimerError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "timerAccessError",
        "event": "timer access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of timer access error",
        "classDescription": "class contained all basic information/functinality of all timer access error of the core"
    }
