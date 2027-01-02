"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerSerializationErrors.failedDeserializeTimer import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeTimer_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeTimer

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeTimer
    target = TimerTarget()
    mothers = (TimerSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "timerSerializationError",
        "event": "failed deserialize timer",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize timer error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize timer error"
    }
