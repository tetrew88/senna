"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileLifeCycleEvents.secretKeyFileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileTimeToLiveUpdated
    target = SecretKeyFileTarget()
    mothers = (FileTimeToLiveUpdated, SecretKeyFileLifeCycleEvent)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "secretKeyFileLifeCycleEvent",
        "event": "secret key file time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file time to live updated event",
        "classDescription": "class contained all basic information/functinality of a secret key file time to live updated event"
    }
