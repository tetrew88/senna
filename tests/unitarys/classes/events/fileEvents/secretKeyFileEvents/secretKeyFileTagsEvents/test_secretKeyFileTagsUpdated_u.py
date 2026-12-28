"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileTagsEvents.secretKeyFileTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileTagsUpdated
    target = SecretKeyFileTarget()
    mothers = (FileTagsUpdated, SecretKeyFileTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "secretKeyFileTagsEvent",
        "event": "secret key file tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file tags updated event",
        "classDescription": "class contained all basic information/functinality of a secret key file tags updated event"
    }
