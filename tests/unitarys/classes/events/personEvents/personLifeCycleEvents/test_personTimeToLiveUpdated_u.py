"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personLifeCycleEvents.personTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_personTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonTimeToLiveUpdated
    target = PersonTarget()
    mothers = (PersonLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "personLifeCycleEvent",
        "event": "person time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person time to live updated event",
        "classDescription": "class contained all basic information/functinality of a person time to live updated event"
    }
