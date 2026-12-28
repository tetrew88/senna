"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStorageEvents.secretKeyUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyUnregistered
    target = SecretKeyTarget()
    mothers = (SecretKeyStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "secretKeyStorageEvent",
        "event": "secret key unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key unregistered event",
        "classDescription": "class contained all basic information/functinality of a secret key unregistered event"
    }
