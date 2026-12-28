"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStorageEvents.secretKeyFileSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileSaved
    target = SecretKeyFileTarget()
    mothers = (FileSaved, SecretKeyFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "secretKeyFileStorageEvent",
        "event": "secret key file saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file saved event",
        "classDescription": "class contained all basic information/functinality of a secret key file saved event"
    }
