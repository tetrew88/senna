"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventLifeCycleErrors.eventLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventLifeCycleError
    target = EventTarget()
    mothers = (ClassLifeCycleError, EventError)
    defaultValues = {
        "eventType": "eventLifeCycleError",
        "event": "event life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of event life cycle error",
        "classDescription": "class contained all basic information/functinality of all event life cycle error of the core"
    }
