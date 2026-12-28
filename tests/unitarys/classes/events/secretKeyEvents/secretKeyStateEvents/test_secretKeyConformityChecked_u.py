"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStateEvents.secretKeyConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyConformityChecked
    target = SecretKeyTarget()
    mothers = (SecretKeyStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "secretKeyStateEvent",
        "event": "secret key conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key conformity checked event",
        "classDescription": "class contained all basic information/functinality of a secret key conformity checked event"
    }
