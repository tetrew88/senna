"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStateEvents.secretKeyDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyDisabled
    target = SecretKeyTarget()
    mothers = (SecretKeyStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "secretKeyStateEvent",
        "event": "secret key disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key disabled event",
        "classDescription": "class contained all basic information/functinality of a secret key disabled event"
    }
