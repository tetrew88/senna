"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileLifeCycleEvents.secretKeyFileInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileInitialized
    target = SecretKeyFileTarget()
    mothers = (FileInitialized, SecretKeyFileLifeCycleEvent)
    defaultValues = {
        "eventType": "secretKeyFileLifeCycleEvent",
        "event": "secret key file initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file initialized event",
        "classDescription": "class contained all basic information/functinality of a secret key file initialized event"
    }
