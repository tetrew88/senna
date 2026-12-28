"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileMetadataEvents.secretKeyFileMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileMetadataEvent
    target = SecretKeyFileTarget()
    mothers = (FileMetadataEvent, SecretKeyFileEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "secretKeyFileMetadataEvent",
        "event": "secret key file metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file metadata event",
        "classDescription": "class contained all basic information/functinality of a secret key file metadata event"
    }
