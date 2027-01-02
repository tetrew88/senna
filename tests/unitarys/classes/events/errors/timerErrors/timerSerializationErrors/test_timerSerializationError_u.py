"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerSerializationErrors.timerSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerSerializationError
    target = TimerTarget()
    mothers = (ClassSerializationError, TimerError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "timerSerializationError",
        "event": "timer serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of timer serialization error",
        "classDescription": "class contained all basic information/functinality of all timer serialization error of the core"
    }
