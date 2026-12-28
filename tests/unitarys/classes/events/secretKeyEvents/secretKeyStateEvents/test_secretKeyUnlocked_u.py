"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStateEvents.secretKeyUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyUnlocked
    target = SecretKeyTarget()
    mothers = (SecretKeyStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "secretKeyStateEvent",
        "event": "secret key unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key unlocked event",
        "classDescription": "class contained all basic information/functinality of a secret key unlocked event"
    }
