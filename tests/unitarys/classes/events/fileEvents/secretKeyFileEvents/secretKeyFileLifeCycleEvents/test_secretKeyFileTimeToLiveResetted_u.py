"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileLifeCycleEvents.secretKeyFileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileTimeToLiveResetted
    target = SecretKeyFileTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (FileTimeToLiveResetted, SecretKeyFileTimeToLiveUpdated)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "secretKeyFileLifeCycleEvent",
        "event": "secret key file time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a secret key file time to live resetted event"
    }
