"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyAccessEvents.secretKeyInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyInspected
    target = SecretKeyTarget()
    mothers = (SecretKeyAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "secretKeyAccessEvent",
        "event": "secret key inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key inspected event",
        "classDescription": "class contained all basic information/functinality of a secret key inspected event"
    }
