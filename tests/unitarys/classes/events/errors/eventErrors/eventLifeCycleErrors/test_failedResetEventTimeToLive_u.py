"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventLifeCycleErrors.failedResetEventTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetEventTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetEventTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetEventTimeToLive
    target = EventTarget()
    mothers = (EventLifeCycleError,)
    defaultValues = {
        "eventType": "eventLifeCycleError",
        "event": "failed reset event time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset event time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset event time to live error"
    }
