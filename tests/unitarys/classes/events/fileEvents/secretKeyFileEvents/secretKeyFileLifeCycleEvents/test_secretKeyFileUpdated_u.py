"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileLifeCycleEvents.secretKeyFileUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileUpdated
    target = SecretKeyFileTarget()
    mothers = (FileUpdated, SecretKeyFileLifeCycleEvent)
    defaultValues = {
        "eventType": "secretKeyFileLifeCycleEvent",
        "event": "secret key file updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file updated event",
        "classDescription": "class contained all basic information/functinality of a secret key file updated event"
    }
