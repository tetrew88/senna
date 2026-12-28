"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyLifeCycleEvents.secretKeyCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyCreated
    target = SecretKeyTarget()
    mothers = (SecretKeyLifeCycleEvent,)
    defaultValues = {
        "eventType": "secretKeyLifeCycleEvent",
        "event": "secret key created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key created event",
        "classDescription": "class contained all basic information/functinality of a secret key created event"
    }
