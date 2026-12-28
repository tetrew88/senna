"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileMetadataEvents.secretKeyFileIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileIdentityUpdated
    target = SecretKeyFileTarget()
    mothers = (FileIdentityUpdated, SecretKeyFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "secretKeyFileMetadataEvent",
        "event": "secret key file identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file identity updated event",
        "classDescription": "class contained all basic information/functinality of a secret key file identity updated event"
    }
