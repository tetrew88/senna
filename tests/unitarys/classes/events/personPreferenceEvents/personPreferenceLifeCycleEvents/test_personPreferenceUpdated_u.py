"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceLifeCycleEvents.personPreferenceUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceUpdated
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceLifeCycleEvent,)
    defaultValues = {
        "eventType": "personPreferenceLifeCycleEvent",
        "event": "person preference updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference updated event",
        "classDescription": "class contained all basic information/functinality of a person preference updated event"
    }
