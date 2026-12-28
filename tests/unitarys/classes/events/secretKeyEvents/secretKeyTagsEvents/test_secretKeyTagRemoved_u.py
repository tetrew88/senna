"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyTagsEvents.secretKeyTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyTagRemoved
    target = SecretKeyTarget()
    mothers = (SecretKeyTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "secretKeyTagsEvent",
        "event": "secret key tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key tag removed event",
        "classDescription": "class contained all basic information/functinality of a secret key tag removed event"
    }
