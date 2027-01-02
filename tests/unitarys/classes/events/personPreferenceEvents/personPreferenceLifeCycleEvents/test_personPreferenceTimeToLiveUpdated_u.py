"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceLifeCycleEvents.personPreferenceTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceTimeToLiveUpdated
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "personPreferenceLifeCycleEvent",
        "event": "person preference time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference time to live updated event",
        "classDescription": "class contained all basic information/functinality of a person preference time to live updated event"
    }
