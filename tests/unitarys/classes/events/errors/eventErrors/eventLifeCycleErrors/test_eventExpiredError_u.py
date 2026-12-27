"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventLifeCycleErrors.eventExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventExpiredError
    target = EventTarget()
    mothers = (EventLifeCycleError,)
    defaultValues = {
        "eventType": "eventLifeCycleError",
        "event": "event expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of event expired error",
        "classDescription": "class contained all basic information/functinality of an event expired error"
    }
