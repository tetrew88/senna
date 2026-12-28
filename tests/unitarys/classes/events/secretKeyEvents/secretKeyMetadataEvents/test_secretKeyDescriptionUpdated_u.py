"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyMetadataEvents.secretKeyDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyDescriptionUpdated
    target = SecretKeyTarget()
    mothers = (SecretKeyMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "secretKeyMetadataEvent",
        "event": "secret key description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key description updated event",
        "classDescription": "class contained all basic information/functinality of a secret key description updated event"
    }
