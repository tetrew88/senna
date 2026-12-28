"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStateEvents.secretKeyFilePriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFilePriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFilePriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFilePriorityChanged
    target = SecretKeyFileTarget()
    mothers = (FilePriorityChanged, SecretKeyFileStateChanged)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "secretKeyFileStateEvent",
        "event": "secret key file priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file priority changed event",
        "classDescription": "class contained all basic information/functinality of a secret key file priority changed event"
    }
