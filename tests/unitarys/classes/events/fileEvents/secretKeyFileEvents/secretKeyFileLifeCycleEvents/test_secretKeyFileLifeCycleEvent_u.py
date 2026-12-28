"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileLifeCycleEvents.secretKeyFileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileLifeCycleEvent
    target = SecretKeyFileTarget()
    mothers = (FileLifeCycleEvent, SecretKeyFileEvent)
    defaultValues = {
        "eventType": "secretKeyFileLifeCycleEvent",
        "event": "secret key file life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file life cycle event",
        "classDescription": "class contained all basic information/functinality of a secret key file life cycle event"
    }
