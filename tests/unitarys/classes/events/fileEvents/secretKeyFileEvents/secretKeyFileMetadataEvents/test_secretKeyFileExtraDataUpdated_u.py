"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileMetadataEvents.secretKeyFileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileExtraDataUpdated
    target = SecretKeyFileTarget()
    mothers = (FileExtraDataUpdated, SecretKeyFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "secretKeyFileMetadataEvent",
        "event": "secret key file extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file extra data updated event",
        "classDescription": "class contained all basic information/functinality of a secret key file extra data updated event"
    }
