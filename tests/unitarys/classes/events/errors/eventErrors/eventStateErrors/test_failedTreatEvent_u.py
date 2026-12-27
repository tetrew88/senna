"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.failedTreatEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedTreatEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedTreatEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedTreatEvent
    target = EventTarget()
    mothers = (EventStateError,)
    defaultValues = {
        "stateName": "processed",
        "oldState": "False",
        "newState": "True",
        "eventType": "eventStateError",
        "event": "failed treat event",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed treat event error",
        "classDescription": "class contained all basic information/functinality of a failed treat event error"
    }
