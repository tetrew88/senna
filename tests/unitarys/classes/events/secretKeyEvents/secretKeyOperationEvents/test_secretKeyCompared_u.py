"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyOperationEvents.secretKeyCompared import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyCompared_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyCompared

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyCompared
    target = SecretKeyTarget()
    mothers = (SecretKeyOperationEvent,)
    defaultValues = {
        "secretKeyAction": "compare",
        "eventType": "secretKeyOperationEvent",
        "event": "secret key compared",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key compared event",
        "classDescription": "class contained all basic information/functinality of a secret key compared event"
    }
