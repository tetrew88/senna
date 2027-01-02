"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personLifeCycleEvents.personUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_personUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonUpdated
    target = PersonTarget()
    mothers = (PersonLifeCycleEvent,)
    defaultValues = {
        "eventType": "personLifeCycleEvent",
        "event": "person updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person updated event",
        "classDescription": "class contained all basic information/functinality of a person updated event"
    }
