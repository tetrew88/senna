"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationLifeCycleEvents.personAuthorizationTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationTimeToLiveResetted
    target = PersonAuthorizationTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (PersonAuthorizationTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "personAuthorizationLifeCycleEvent",
        "event": "person authorization time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a person authorization time to live resetted event"
    }
