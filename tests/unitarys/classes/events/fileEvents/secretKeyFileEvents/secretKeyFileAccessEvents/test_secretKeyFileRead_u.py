"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileAccessEvents.secretKeyFileRead import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileRead_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileRead

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileRead
    target = SecretKeyFileTarget()
    mothers = (FileRead, SecretKeyFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "secretKeyFileAccessEvent",
        "event": "secret key file read",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file read event",
        "classDescription": "class contained all basic information/functinality of a secret key file read event"
    }
