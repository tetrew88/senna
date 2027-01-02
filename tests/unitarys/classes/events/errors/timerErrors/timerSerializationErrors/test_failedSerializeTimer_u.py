"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerSerializationErrors.failedSerializeTimer import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeTimer_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeTimer

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeTimer
    target = TimerTarget()
    mothers = (TimerSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "timerSerializationError",
        "event": "failed serialize timer",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize timer error",
        "classDescription": "class contained all basic information/functinality of a failed serialize timer error"
    }
