"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStorageEvents.secretKeyFileLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileLoaded
    target = SecretKeyFileTarget()
    mothers = (FileLoaded, SecretKeyFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "secretKeyFileStorageEvent",
        "event": "secret key file loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file loaded event",
        "classDescription": "class contained all basic information/functinality of a secret key file loaded event"
    }
