"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStateEvents.secretKeyFileActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileActivated
    target = SecretKeyFileTarget()
    mothers = (FileActivated, SecretKeyFileStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "secretKeyFileStateEvent",
        "event": "secret key file activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file activated event",
        "classDescription": "class contained all basic information/functinality of a secret key file activated event"
    }
