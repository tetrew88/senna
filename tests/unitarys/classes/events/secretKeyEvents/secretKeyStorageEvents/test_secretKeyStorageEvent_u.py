"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStorageEvents.secretKeyStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyStorageEvent
    target = SecretKeyTarget()
    mothers = (ClassStorageEvent, SecretKeyEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "secretKeyStorageEvent",
        "event": "secret key storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key storage event",
        "classDescription": "class contained all basic information/functinality of a secret key storage event"
    }
