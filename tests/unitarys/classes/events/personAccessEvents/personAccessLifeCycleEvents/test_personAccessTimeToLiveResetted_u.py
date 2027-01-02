"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessLifeCycleEvents.personAccessTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessTimeToLiveResetted
    target = PersonAccessTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (PersonAccessTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "personAccessLifeCycleEvent",
        "event": "person access time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a person access time to live resetted event"
    }
