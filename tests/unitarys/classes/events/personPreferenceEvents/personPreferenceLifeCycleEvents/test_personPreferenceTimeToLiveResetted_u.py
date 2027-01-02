"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceLifeCycleEvents.personPreferenceTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceTimeToLiveResetted
    target = PersonPreferenceTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (PersonPreferenceTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "personPreferenceLifeCycleEvent",
        "event": "person preference time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a person preference time to live resetted event"
    }
