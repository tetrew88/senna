"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventLifeCycleErrors.failedUpdateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEvent
    target = EventTarget()
    mothers = (EventLifeCycleError,)
    defaultValues = {
        "eventType": "eventLifeCycleError",
        "event": "failed update event",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update event error",
        "classDescription": "class contained all basic information/functinality of a failed update event error"
    }
