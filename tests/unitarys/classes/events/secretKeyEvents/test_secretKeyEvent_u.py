"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyEvent
    target = SecretKeyTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "secretKeyEvent",
        "event": "secret key event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key event",
        "classDescription": "class contained all basic information/functinality of all secret key event of the core"
    }
