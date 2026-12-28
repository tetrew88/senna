"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyLifeCycleEvents.secretKeyTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyTimeToLiveUpdated
    target = SecretKeyTarget()
    mothers = (SecretKeyLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "secretKeyLifeCycleEvent",
        "event": "secret key time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key time to live updated event",
        "classDescription": "class contained all basic information/functinality of a secret key time to live updated event"
    }
