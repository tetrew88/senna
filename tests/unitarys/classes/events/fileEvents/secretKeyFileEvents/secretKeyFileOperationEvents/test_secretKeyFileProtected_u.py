"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileOperationEvents.secretKeyFileProtected import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileProtected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileProtected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileProtected
    target = SecretKeyFileTarget()
    mothers = (SecretKeyFileOperationEvent,)
    defaultValues = {
        "fileAction": "protect",
        "eventType": "secretKeyFileOperationEvent",
        "event": "secret key file protected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file protected event",
        "classDescription": "class contained all basic information/functinality of a secret key file protected event"
    }
