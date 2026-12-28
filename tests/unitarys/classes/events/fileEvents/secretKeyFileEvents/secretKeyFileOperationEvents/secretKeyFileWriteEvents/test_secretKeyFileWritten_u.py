"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileOperationEvents.secretKeyFileWriteEvents.secretKeyFileWritten import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileWritten_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileWritten

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileWritten
    target = SecretKeyFileTarget()
    mothers = (FileWritten, SecretKeyFileWriteEvent)
    defaultValues = {
        "fileAction": "write",
        "eventType": "secretKeyFileWriteEvent",
        "event": "secret key file written",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file written event",
        "classDescription": "class contained all basic information/functinality of a secret key file written event"
    }
