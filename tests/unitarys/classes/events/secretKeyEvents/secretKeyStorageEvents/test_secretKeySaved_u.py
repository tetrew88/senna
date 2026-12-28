"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStorageEvents.secretKeySaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeySaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeySaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeySaved
    target = SecretKeyTarget()
    mothers = (SecretKeyStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "secretKeyStorageEvent",
        "event": "secret key saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key saved event",
        "classDescription": "class contained all basic information/functinality of a secret key saved event"
    }
