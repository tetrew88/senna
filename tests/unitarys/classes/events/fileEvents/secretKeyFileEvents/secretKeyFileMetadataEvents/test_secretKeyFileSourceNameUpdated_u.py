"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileMetadataEvents.secretKeyFileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileSourceNameUpdated
    target = SecretKeyFileTarget()
    mothers = (FileSourceNameUpdated, SecretKeyFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "secretKeyFileMetadataEvent",
        "event": "secret key file source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file source name updated event",
        "classDescription": "class contained all basic information/functinality of a secret key file source name updated event"
    }
