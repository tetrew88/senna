"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileAccessEvents.secretKeyFileInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileInspected
    target = SecretKeyFileTarget()
    mothers = (FileInspected, SecretKeyFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "secretKeyFileAccessEvent",
        "event": "secret key file inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file inspected event",
        "classDescription": "class contained all basic information/functinality of a secret key file inspected event"
    }
