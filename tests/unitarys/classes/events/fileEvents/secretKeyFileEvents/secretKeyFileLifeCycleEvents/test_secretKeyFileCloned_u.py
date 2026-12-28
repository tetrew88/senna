"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileLifeCycleEvents.secretKeyFileCloned import *
from tests.commons.commonOperationTests_u import *

class Test_secretKeyFileCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = SecretKeyFileCloned
    target = SecretKeyFileTarget()
    mothers = (FileCloned, SecretKeyFileLifeCycleEvent)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "secretKeyFileLifeCycleEvent",
        "event": "secret key file cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file cloned event",
        "classDescription": "class contained all basic information/functinality of a secret key file cloned event"
    }
