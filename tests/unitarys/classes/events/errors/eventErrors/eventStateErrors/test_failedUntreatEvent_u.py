"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.failedUntreatEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUntreatEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUntreatEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUntreatEvent
    target = EventTarget()
    mothers = (EventStateError,)
    defaultValues = {
        "stateName": "processed",
        "oldState": "True",
        "newState": "False",
        "eventType": "eventStateError",
        "event": "failed untreat event",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed untreat event error",
        "classDescription": "class contained all basic information/functinality of a failed untreat event error"
    }
