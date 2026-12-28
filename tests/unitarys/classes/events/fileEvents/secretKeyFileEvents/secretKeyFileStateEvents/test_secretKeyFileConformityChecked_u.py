"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStateEvents.secretKeyFileConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileConformityChecked
    target = SecretKeyFileTarget()
    mothers = (FileConformityChecked, SecretKeyFileStateChanged)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "secretKeyFileStateEvent",
        "event": "secret key file conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file conformity checked event",
        "classDescription": "class contained all basic information/functinality of a secret key file conformity checked event"
    }
