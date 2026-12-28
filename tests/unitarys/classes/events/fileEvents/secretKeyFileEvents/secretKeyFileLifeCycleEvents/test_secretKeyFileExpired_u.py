"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileLifeCycleEvents.secretKeyFileExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileExpired
    target = SecretKeyFileTarget()
    mothers = (FileExpired, SecretKeyFileLifeCycleEvent)
    defaultValues = {
        "eventType": "secretKeyFileLifeCycleEvent",
        "event": "secret key file expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file expired event",
        "classDescription": "class contained all basic information/functinality of a secret key file expired event"
    }
