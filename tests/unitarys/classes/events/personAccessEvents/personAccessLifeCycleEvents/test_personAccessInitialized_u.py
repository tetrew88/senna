"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessLifeCycleEvents.personAccessInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessInitialized
    target = PersonAccessTarget()
    mothers = (PersonAccessLifeCycleEvent,)
    defaultValues = {
        "eventType": "personAccessLifeCycleEvent",
        "event": "person access initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access initialized event",
        "classDescription": "class contained all basic information/functinality of a person access initialized event"
    }
