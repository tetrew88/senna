"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStateEvents.secretKeyActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyActivated
    target = SecretKeyTarget()
    mothers = (SecretKeyStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "secretKeyStateEvent",
        "event": "secret key activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key activated event",
        "classDescription": "class contained all basic information/functinality of a secret key activated event"
    }
