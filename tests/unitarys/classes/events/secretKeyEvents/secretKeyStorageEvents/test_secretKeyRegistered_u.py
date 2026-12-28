"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStorageEvents.secretKeyRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyRegistered
    target = SecretKeyTarget()
    mothers = (SecretKeyStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "secretKeyStorageEvent",
        "event": "secret key registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key registered event",
        "classDescription": "class contained all basic information/functinality of a secret key registered event"
    }
