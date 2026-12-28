"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStateEvents.secretKeyFileStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileStateEvent
    target = SecretKeyFileTarget()
    mothers = (FileStateEvent, SecretKeyFileEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "secretKeyFileStateEvent",
        "event": "secret key file state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file state event",
        "classDescription": "class contained all basic information/functinality of a secret key file state event"
    }
