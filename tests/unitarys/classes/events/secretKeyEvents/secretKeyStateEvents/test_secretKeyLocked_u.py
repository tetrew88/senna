"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStateEvents.secretKeyLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyLocked
    target = SecretKeyTarget()
    mothers = (SecretKeyStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "secretKeyStateEvent",
        "event": "secret key locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key locked event",
        "classDescription": "class contained all basic information/functinality of a secret key locked event"
    }
