"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileOperationEvents.secretKeyFileManipulationEvents.secretKeyFileDeleted import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileDeleted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileDeleted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileDeleted
    target = SecretKeyFileTarget()
    mothers = (FileDeleted, SecretKeyFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "delete",
        "eventType": "secretKeyFileManipulationEvent",
        "event": "secret key file deleted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file deleted event",
        "classDescription": "class contained all basic information/functinality of a secret key file deleted event"
    }
