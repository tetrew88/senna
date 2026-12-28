"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyMetadataEvents.secretKeyExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyExtraDataUpdated
    target = SecretKeyTarget()
    mothers = (SecretKeyMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "secretKeyMetadataEvent",
        "event": "secret key extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key extra data updated event",
        "classDescription": "class contained all basic information/functinality of a secret key extra data updated event"
    }
