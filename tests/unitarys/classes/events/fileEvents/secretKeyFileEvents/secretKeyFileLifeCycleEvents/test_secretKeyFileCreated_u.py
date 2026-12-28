"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileLifeCycleEvents.secretKeyFileCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileCreated
    target = SecretKeyFileTarget()
    mothers = (FileCreated, SecretKeyFileLifeCycleEvent)
    defaultValues = {
        "eventType": "secretKeyFileLifeCycleEvent",
        "event": "secret key file created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file created event",
        "classDescription": "class contained all basic information/functinality of a secret key file created event"
    }
