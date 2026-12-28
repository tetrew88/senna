"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyOperationEvents.secretKeyReplaced import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyReplaced_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyReplaced

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyReplaced
    target = SecretKeyTarget()
    mothers = (SecretKeyOperationEvent,)
    defaultValues = {
        "secretKeyAction": "replace",
        "eventType": "secretKeyOperationEvent",
        "event": "secret key replaced",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key replaced event",
        "classDescription": "class contained all basic information/functinality of a secret key replaced event"
    }
