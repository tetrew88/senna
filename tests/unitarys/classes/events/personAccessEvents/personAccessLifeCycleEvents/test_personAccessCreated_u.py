"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessLifeCycleEvents.personAccessCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessCreated
    target = PersonAccessTarget()
    mothers = (PersonAccessLifeCycleEvent,)
    defaultValues = {
        "eventType": "personAccessLifeCycleEvent",
        "event": "person access created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access created event",
        "classDescription": "class contained all basic information/functinality of a person access created event"
    }
