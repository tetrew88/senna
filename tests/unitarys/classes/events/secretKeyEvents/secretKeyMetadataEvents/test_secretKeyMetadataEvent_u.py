"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyMetadataEvents.secretKeyMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyMetadataEvent
    target = SecretKeyTarget()
    mothers = (ClassMetadataEvent, SecretKeyEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "secretKeyMetadataEvent",
        "event": "secret key metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key metadata event",
        "classDescription": "class contained all basic information/functinality of a secret key metadata event"
    }
