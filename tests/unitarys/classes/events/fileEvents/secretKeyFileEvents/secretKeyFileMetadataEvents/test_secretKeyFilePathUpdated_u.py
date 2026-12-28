"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileMetadataEvents.secretKeyFilePathUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFilePathUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFilePathUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFilePathUpdated
    target = SecretKeyFileTarget()
    mothers = (FilePathUpdated, SecretKeyFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "filePath",
        "eventType": "secretKeyFileMetadataEvent",
        "event": "secret key file path updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file path updated event",
        "classDescription": "class contained all basic information/functinality of a secret key file path updated event"
    }
