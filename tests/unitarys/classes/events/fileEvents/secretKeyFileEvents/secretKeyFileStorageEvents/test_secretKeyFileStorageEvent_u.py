"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStorageEvents.secretKeyFileStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileStorageEvent
    target = SecretKeyFileTarget()
    mothers = (FileStorageEvent, SecretKeyFileEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "secretKeyFileStorageEvent",
        "event": "secret key file storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file storage event",
        "classDescription": "class contained all basic information/functinality of a secret key file storage event"
    }
