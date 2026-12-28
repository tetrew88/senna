"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStateEvents.secretKeyStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyStateChanged
    target = SecretKeyTarget()
    mothers = (SecretKeyStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "secretKeyStateEvent",
        "event": "secret key state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key state changed event",
        "classDescription": "class contained all basic information/functinality of a secret key state changed event"
    }
