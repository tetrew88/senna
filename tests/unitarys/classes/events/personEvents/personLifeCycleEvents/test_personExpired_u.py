"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personLifeCycleEvents.personExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_personExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonExpired
    target = PersonTarget()
    mothers = (PersonLifeCycleEvent,)
    defaultValues = {
        "eventType": "personLifeCycleEvent",
        "event": "person expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person expired event",
        "classDescription": "class contained all basic information/functinality of a person expired event"
    }
