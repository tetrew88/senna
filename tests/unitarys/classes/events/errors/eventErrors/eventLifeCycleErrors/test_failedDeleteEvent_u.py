"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventLifeCycleErrors.failedDeleteEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeleteEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeleteEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeleteEvent
    target = EventTarget()
    mothers = (EventLifeCycleError,)
    defaultValues = {
        "eventType": "eventLifeCycleError",
        "event": "failed delete event",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed delete event error",
        "classDescription": "class contained all basic information/functinality of a failed delete event error"
    }
