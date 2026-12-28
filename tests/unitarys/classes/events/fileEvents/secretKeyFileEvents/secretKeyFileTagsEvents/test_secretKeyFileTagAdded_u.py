"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileTagsEvents.secretKeyFileTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileTagAdded
    target = SecretKeyFileTarget()
    mothers = (FileTagAdded, SecretKeyFileTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "secretKeyFileTagsEvent",
        "event": "secret key file tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file tag added event",
        "classDescription": "class contained all basic information/functinality of a secret key file tag added event"
    }
