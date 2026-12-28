"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileOperationEvents.secretKeyFileManipulationEvents.secretKeyFileManipulationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileManipulationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileManipulationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileManipulationEvent
    target = SecretKeyFileTarget()
    mothers = (FileManipulationEvent, SecretKeyFileOperationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "",
        "eventType": "secretKeyFileManipulationEvent",
        "event": "secret key file manipulation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file manipulation event",
        "classDescription": "class contained all basic information/functinality of a secret key file manipulation event"
    }
