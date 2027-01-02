"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personLifeCycleEvents.personInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_personInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonInitialized
    target = PersonTarget()
    mothers = (PersonLifeCycleEvent,)
    defaultValues = {
        "eventType": "personLifeCycleEvent",
        "event": "person initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person initialized event",
        "classDescription": "class contained all basic information/functinality of a person initialized event"
    }
