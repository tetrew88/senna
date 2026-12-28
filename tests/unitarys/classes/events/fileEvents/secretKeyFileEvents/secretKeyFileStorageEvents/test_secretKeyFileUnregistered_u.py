"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStorageEvents.secretKeyFileUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileUnregistered
    target = SecretKeyFileTarget()
    mothers = (FileUnregistered, SecretKeyFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "secretKeyFileStorageEvent",
        "event": "secret key file unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file unregistered event",
        "classDescription": "class contained all basic information/functinality of a secret key file unregistered event"
    }
