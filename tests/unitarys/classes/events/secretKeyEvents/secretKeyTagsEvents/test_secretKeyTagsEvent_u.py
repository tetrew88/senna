"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyTagsEvents.secretKeyTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyTagsEvent
    target = SecretKeyTarget()
    mothers = (ClassTagsEvent, SecretKeyEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "secretKeyTagsEvent",
        "event": "secret key tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key tags event",
        "classDescription": "class contained all basic information/functinality of a secret key tags event"
    }
