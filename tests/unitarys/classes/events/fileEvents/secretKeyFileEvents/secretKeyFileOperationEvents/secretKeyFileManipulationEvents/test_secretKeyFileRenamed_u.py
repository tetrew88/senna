"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileOperationEvents.secretKeyFileManipulationEvents.secretKeyFileRenamed import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileRenamed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileRenamed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileRenamed
    target = SecretKeyFileTarget()
    mothers = (FileRenamed, SecretKeyFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "rename",
        "eventType": "secretKeyFileManipulationEvent",
        "event": "secret key file renamed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file renamed event",
        "classDescription": "class contained all basic information/functinality of a secret key file renamed event"
    }
