"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStateEvents.secretKeyModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyModificationDenied
    target = SecretKeyTarget()
    mothers = (SecretKeyStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "secretKeyStateEvent",
        "event": "secret key modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of secret key modification denied event",
        "classDescription": "class contained all basic information/functinality of a secret key modification denied event"
    }
