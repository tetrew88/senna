"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileOperationEvents.secretKeyFileManipulationEvents.secretKeyFileCopied import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileCopied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileCopied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileCopied
    target = SecretKeyFileTarget()
    mothers = (FileCopied, SecretKeyFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "copy",
        "eventType": "secretKeyFileManipulationEvent",
        "event": "secret key file copied",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file copied event",
        "classDescription": "class contained all basic information/functinality of a secret key file copied event"
    }
