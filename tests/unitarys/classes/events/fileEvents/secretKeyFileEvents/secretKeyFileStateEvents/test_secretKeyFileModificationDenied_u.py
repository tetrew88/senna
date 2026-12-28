"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStateEvents.secretKeyFileModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileModificationDenied
    target = SecretKeyFileTarget()
    mothers = (FileModificationDenied, SecretKeyFileStateEvent)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "secretKeyFileStateEvent",
        "event": "secret key file modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of secret key file modification denied event",
        "classDescription": "class contained all basic information/functinality of a secret key file modification denied event"
    }
