"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStateEvents.secretKeyFileLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileLocked
    target = SecretKeyFileTarget()
    mothers = (FileLocked, SecretKeyFileStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "secretKeyFileStateEvent",
        "event": "secret key file locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file locked event",
        "classDescription": "class contained all basic information/functinality of a secret key file locked event"
    }
