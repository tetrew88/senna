"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyLifeCycleEvents.secretKeyCloned import *
from tests.commons.commonOperationTests_u import *

class Test_secretKeyCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = SecretKeyCloned
    target = SecretKeyTarget()
    mothers = (SecretKeyLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "secretKeyLifeCycleEvent",
        "event": "secret key cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key cloned event",
        "classDescription": "class contained all basic information/functinality of a secret key cloned event"
    }
