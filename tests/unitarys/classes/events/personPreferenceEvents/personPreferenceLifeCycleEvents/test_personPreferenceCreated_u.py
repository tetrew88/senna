"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceLifeCycleEvents.personPreferenceCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceCreated
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceLifeCycleEvent,)
    defaultValues = {
        "eventType": "personPreferenceLifeCycleEvent",
        "event": "person preference created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference created event",
        "classDescription": "class contained all basic information/functinality of a person preference created event"
    }
