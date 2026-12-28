"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyLifeCycleEvents.secretKeyExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyExpired
    target = SecretKeyTarget()
    mothers = (SecretKeyLifeCycleEvent,)
    defaultValues = {
        "eventType": "secretKeyLifeCycleEvent",
        "event": "secret key expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key expired event",
        "classDescription": "class contained all basic information/functinality of a secret key expired event"
    }
