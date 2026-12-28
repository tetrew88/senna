"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileEvent
    target = SecretKeyFileTarget()
    mothers = (FileEvent,)
    defaultValues = {
        "eventType": "secretKeyFileEvent",
        "event": "secret key file event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file event",
        "classDescription": "class contained all basic information/functinality of all secret key file event of the core"
    }
