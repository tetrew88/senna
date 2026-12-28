"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyLifeCycleEvents.secretKeyUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyUpdated
    target = SecretKeyTarget()
    mothers = (SecretKeyLifeCycleEvent,)
    defaultValues = {
        "eventType": "secretKeyLifeCycleEvent",
        "event": "secret key updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key updated event",
        "classDescription": "class contained all basic information/functinality of a secret key updated event"
    }
