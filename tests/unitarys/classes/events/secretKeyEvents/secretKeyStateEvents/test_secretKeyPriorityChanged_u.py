"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStateEvents.secretKeyPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyPriorityChanged
    target = SecretKeyTarget()
    mothers = (SecretKeyStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "secretKeyStateEvent",
        "event": "secret key priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key priority changed event",
        "classDescription": "class contained all basic information/functinality of a secret key priority changed event"
    }
