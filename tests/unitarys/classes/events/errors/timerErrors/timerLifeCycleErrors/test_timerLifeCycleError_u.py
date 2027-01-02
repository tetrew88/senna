"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerLifeCycleErrors.timerLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerLifeCycleError
    target = TimerTarget()
    mothers = (ClassLifeCycleError, TimerError)
    defaultValues = {
        "eventType": "timerLifeCycleError",
        "event": "timer life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of timer life cycle error",
        "classDescription": "class contained all basic information/functinality of all timer life cycle error of the core"
    }
