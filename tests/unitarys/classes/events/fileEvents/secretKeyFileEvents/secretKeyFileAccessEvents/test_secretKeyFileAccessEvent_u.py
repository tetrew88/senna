"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileAccessEvents.secretKeyFileAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileAccessEvent
    target = SecretKeyFileTarget()
    mothers = (FileAccessEvent, SecretKeyFileEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "secretKeyFileAccessEvent",
        "event": "secret key file access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file access event",
        "classDescription": "class contained all basic information/functinality of a secret key file access event"
    }
