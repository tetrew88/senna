"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyLifeCycleEvents.secretKeyInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyInitialized
    target = SecretKeyTarget()
    mothers = (SecretKeyLifeCycleEvent,)
    defaultValues = {
        "eventType": "secretKeyLifeCycleEvent",
        "event": "secret key initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key initialized event",
        "classDescription": "class contained all basic information/functinality of a secret key initialized event"
    }
