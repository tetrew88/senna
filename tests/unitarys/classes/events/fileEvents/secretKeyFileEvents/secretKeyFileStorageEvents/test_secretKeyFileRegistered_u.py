"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStorageEvents.secretKeyFileRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileRegistered
    target = SecretKeyFileTarget()
    mothers = (FileRegistered, SecretKeyFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "secretKeyFileStorageEvent",
        "event": "secret key file registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file registered event",
        "classDescription": "class contained all basic information/functinality of a secret key file registered event"
    }
