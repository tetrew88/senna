"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventLifeCycleErrors.failedCreateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateEvent
    target = EventTarget()
    mothers = (EventLifeCycleError,)
    defaultValues = {
        "eventType": "eventLifeCycleError",
        "event": "failed create event",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create event error",
        "classDescription": "class contained all basic information/functinality of a failed create event error"
    }
