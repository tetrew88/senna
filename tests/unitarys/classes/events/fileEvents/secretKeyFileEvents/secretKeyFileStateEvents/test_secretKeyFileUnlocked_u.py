"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStateEvents.secretKeyFileUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileUnlocked
    target = SecretKeyFileTarget()
    mothers = (FileUnlocked, SecretKeyFileStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "secretKeyFileStateEvent",
        "event": "secret key file unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file unlocked event",
        "classDescription": "class contained all basic information/functinality of a secret key file unlocked event"
    }
