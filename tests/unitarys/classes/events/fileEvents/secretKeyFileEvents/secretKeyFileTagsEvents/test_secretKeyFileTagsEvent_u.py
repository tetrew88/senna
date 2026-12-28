"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileTagsEvents.secretKeyFileTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileTagsEvent
    target = SecretKeyFileTarget()
    mothers = (FileTagsEvent, SecretKeyFileEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "secretKeyFileTagsEvent",
        "event": "secret key file tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file tags event",
        "classDescription": "class contained all basic information/functinality of a secret key file tags event"
    }
