"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessLifeCycleEvents.personAccessUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessUpdated
    target = PersonAccessTarget()
    mothers = (PersonAccessLifeCycleEvent,)
    defaultValues = {
        "eventType": "personAccessLifeCycleEvent",
        "event": "person access updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access updated event",
        "classDescription": "class contained all basic information/functinality of a person access updated event"
    }
