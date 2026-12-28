"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyLifeCycleEvents.secretKeyTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyTimeToLiveResetted
    target = SecretKeyTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (SecretKeyTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "secretKeyLifeCycleEvent",
        "event": "secret key time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a secret key time to live resetted event"
    }
