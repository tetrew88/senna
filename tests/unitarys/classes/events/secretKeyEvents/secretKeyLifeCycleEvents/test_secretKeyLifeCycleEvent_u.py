"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyLifeCycleEvents.secretKeyLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyLifeCycleEvent
    target = SecretKeyTarget()
    mothers = (ClassLifeCycleEvent, SecretKeyEvent)
    defaultValues = {
        "eventType": "secretKeyLifeCycleEvent",
        "event": "secret key life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key life cycle event",
        "classDescription": "class contained all basic information/functinality of a secret key life cycle event"
    }
