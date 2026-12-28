"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStateEvents.secretKeyFileStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileStateChanged
    target = SecretKeyFileTarget()
    mothers = (FileStateChanged, SecretKeyFileStateEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "secretKeyFileStateEvent",
        "event": "secret key file state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file state changed event",
        "classDescription": "class contained all basic information/functinality of a secret key file state changed event"
    }
