"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileOperationEvents.secretKeyFileOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileOperationEvent
    target = SecretKeyFileTarget()
    mothers = (FileOperationEvent, SecretKeyFileEvent)
    defaultValues = {
        "fileAction": "",
        "eventType": "secretKeyFileOperationEvent",
        "event": "secret key file operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file operation event",
        "classDescription": "class contained all basic information/functinality of all secret key file operation event of the core"
    }
