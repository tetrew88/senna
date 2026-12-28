"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileMetadataEvents.secretKeyFileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileDescriptionUpdated
    target = SecretKeyFileTarget()
    mothers = (FileDescriptionUpdated, SecretKeyFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "secretKeyFileMetadataEvent",
        "event": "secret key file description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file description updated event",
        "classDescription": "class contained all basic information/functinality of a secret key file description updated event"
    }
