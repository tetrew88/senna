"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileOperationEvents.secretKeyFileWriteEvents.secretKeyFileWriteEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileWriteEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileWriteEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileWriteEvent
    target = SecretKeyFileTarget()
    mothers = (FileWriteEvent, SecretKeyFileOperationEvent)
    defaultValues = {
        "fileAction": "",
        "eventType": "secretKeyFileWriteEvent",
        "event": "secret key file write event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file write event",
        "classDescription": "class contained all basic information/functinality of a secret key file write event"
    }
