"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationLifeCycleEvents.personAuthorizationTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationTimeToLiveUpdated
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "personAuthorizationLifeCycleEvent",
        "event": "person authorization time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization time to live updated event",
        "classDescription": "class contained all basic information/functinality of a person authorization time to live updated event"
    }
