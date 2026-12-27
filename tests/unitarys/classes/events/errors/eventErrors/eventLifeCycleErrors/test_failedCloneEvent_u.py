"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventLifeCycleErrors.failedCloneEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneEvent
    target = EventTarget()
    mothers = (EventLifeCycleError,)
    defaultValues = {
        "eventType": "eventLifeCycleError",
        "event": "failed clone event",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone event error",
        "classDescription": "class contained all basic information/functinality of a failed clone event error"
    }
