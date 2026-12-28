"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStateEvents.secretKeyStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyStateEvent
    target = SecretKeyTarget()
    mothers = (ClassStateEvent, SecretKeyEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "secretKeyStateEvent",
        "event": "secret key state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key state event",
        "classDescription": "class contained all basic information/functinality of a secret key state event"
    }
