"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStateErrors.failedCheckTimerConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckTimerConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckTimerConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckTimerConformity
    target = TimerTarget()
    mothers = (TimerStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "timerStateError",
        "event": "failed check timer conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check timer conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check timer conformity error"
    }
