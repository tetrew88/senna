"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStorageEvents.secretKeyLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyLoaded
    target = SecretKeyTarget()
    mothers = (SecretKeyStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "secretKeyStorageEvent",
        "event": "secret key loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key loaded event",
        "classDescription": "class contained all basic information/functinality of a secret key loaded event"
    }
