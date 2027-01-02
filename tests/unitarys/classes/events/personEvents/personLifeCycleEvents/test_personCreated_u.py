"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personLifeCycleEvents.personCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_personCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonCreated
    target = PersonTarget()
    mothers = (PersonLifeCycleEvent,)
    defaultValues = {
        "eventType": "personLifeCycleEvent",
        "event": "person created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person created event",
        "classDescription": "class contained all basic information/functinality of a person created event"
    }
