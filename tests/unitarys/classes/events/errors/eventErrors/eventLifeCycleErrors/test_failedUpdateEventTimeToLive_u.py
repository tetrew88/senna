"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventLifeCycleErrors.failedUpdateEventTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEventTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEventTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEventTimeToLive
    target = EventTarget()
    mothers = (EventLifeCycleError,)
    defaultValues = {
        "eventType": "eventLifeCycleError",
        "event": "failed update event time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update event time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update event time to live error"
    }
