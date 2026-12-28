"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyMetadataEvents.secretKeyIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyIdentityUpdated
    target = SecretKeyTarget()
    mothers = (SecretKeyMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "secretKeyMetadataEvent",
        "event": "secret key identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key identity updated event",
        "classDescription": "class contained all basic information/functinality of a secret key identity updated event"
    }
