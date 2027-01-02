"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessLifeCycleEvents.personAccessExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessExpired
    target = PersonAccessTarget()
    mothers = (PersonAccessLifeCycleEvent,)
    defaultValues = {
        "eventType": "personAccessLifeCycleEvent",
        "event": "person access expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access expired event",
        "classDescription": "class contained all basic information/functinality of a person access expired event"
    }
