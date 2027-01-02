"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessLifeCycleEvents.personAccessTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessTimeToLiveUpdated
    target = PersonAccessTarget()
    mothers = (PersonAccessLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "personAccessLifeCycleEvent",
        "event": "person access time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access time to live updated event",
        "classDescription": "class contained all basic information/functinality of a person access time to live updated event"
    }
