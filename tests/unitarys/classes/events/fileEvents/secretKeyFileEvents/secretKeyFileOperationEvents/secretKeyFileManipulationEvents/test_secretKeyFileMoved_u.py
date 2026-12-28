"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileOperationEvents.secretKeyFileManipulationEvents.secretKeyFileMoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileMoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileMoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileMoved
    target = SecretKeyFileTarget()
    mothers = (FileMoved, SecretKeyFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "move",
        "eventType": "secretKeyFileManipulationEvent",
        "event": "secret key file moved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file moved event",
        "classDescription": "class contained all basic information/functinality of a secret key file moved event"
    }
