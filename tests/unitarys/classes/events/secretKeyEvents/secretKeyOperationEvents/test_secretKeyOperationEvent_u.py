"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyOperationEvents.secretKeyOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyOperationEvent
    target = SecretKeyTarget()
    mothers = (SecretKeyEvent,)
    defaultValues = {
        "secretKeyAction": "",
        "eventType": "secretKeyOperationEvent",
        "event": "secret key operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key operation event",
        "classDescription": "class contained all basic information/functinality of all secret key operation event of the core"
    }
