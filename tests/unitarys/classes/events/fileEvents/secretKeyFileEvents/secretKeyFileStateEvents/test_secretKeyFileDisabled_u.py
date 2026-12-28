"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStateEvents.secretKeyFileDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileDisabled
    target = SecretKeyFileTarget()
    mothers = (FileDisabled, SecretKeyFileStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "secretKeyFileStateEvent",
        "event": "secret key file disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file disabled event",
        "classDescription": "class contained all basic information/functinality of a secret key file disabled event"
    }
