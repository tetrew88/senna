"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileTagsEvents.secretKeyFileTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileTagRemoved
    target = SecretKeyFileTarget()
    mothers = (FileTagRemoved, SecretKeyFileTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "secretKeyFileTagsEvent",
        "event": "secret key file tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file tag removed event",
        "classDescription": "class contained all basic information/functinality of a secret key file tag removed event"
    }
