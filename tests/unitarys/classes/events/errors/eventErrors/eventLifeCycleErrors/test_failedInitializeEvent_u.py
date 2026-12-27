"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventLifeCycleErrors.failedInitializeEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeEvent
    target = EventTarget()
    mothers = (EventLifeCycleError,)
    defaultValues = {
        "eventType": "eventLifeCycleError",
        "event": "failed initialize event",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize event error",
        "classDescription": "class contained all basic information/functinality of a failed initialize event error"
    }
