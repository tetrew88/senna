"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventError import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventError
    target = EventTarget()
    mothers = (EventEvent, ClassError)
    defaultValues = {
        "eventType": "eventError",
        "event": "event error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event error",
        "classDescription": "class contained all basic information/functinality of all event error of the core"
    }
