"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyMetadataEvents.secretKeySourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeySourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeySourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeySourceNameUpdated
    target = SecretKeyTarget()
    mothers = (SecretKeyMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "secretKeyMetadataEvent",
        "event": "secret key source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key source name updated event",
        "classDescription": "class contained all basic information/functinality of a secret key source name updated event"
    }
