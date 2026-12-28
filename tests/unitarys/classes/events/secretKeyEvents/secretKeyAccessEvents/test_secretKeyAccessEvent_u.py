"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyAccessEvents.secretKeyAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyAccessEvent
    target = SecretKeyTarget()
    mothers = (ClassAccessEvent, SecretKeyEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "secretKeyAccessEvent",
        "event": "secret key access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key access event",
        "classDescription": "class contained all basic information/functinality of a secret key access event"
    }
