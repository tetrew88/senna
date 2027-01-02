"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personLifeCycleEvents.personTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_personTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonTimeToLiveResetted
    target = PersonTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (PersonTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "personLifeCycleEvent",
        "event": "person time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a person time to live resetted event"
    }
