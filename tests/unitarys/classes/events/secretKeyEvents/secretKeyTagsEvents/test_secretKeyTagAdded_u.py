"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyTagsEvents.secretKeyTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyTagAdded
    target = SecretKeyTarget()
    mothers = (SecretKeyTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "secretKeyTagsEvent",
        "event": "secret key tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key tag added event",
        "classDescription": "class contained all basic information/functinality of a secret key tag added event"
    }
