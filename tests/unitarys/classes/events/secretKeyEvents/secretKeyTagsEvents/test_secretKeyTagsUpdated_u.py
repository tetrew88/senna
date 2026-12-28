"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyTagsEvents.secretKeyTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyTagsUpdated
    target = SecretKeyTarget()
    mothers = (SecretKeyTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "secretKeyTagsEvent",
        "event": "secret key tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key tags updated event",
        "classDescription": "class contained all basic information/functinality of a secret key tags updated event"
    }
