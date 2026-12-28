"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyAccessEvents.secretKeyChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_secretKeyChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = SecretKeyChecksumVerified
    target = SecretKeyTarget()
    mothers = (SecretKeyAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "secretKeyAccessEvent",
        "event": "secret key checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key checksum verified event",
        "classDescription": "class contained all basic information/functinality of a secret key checksum verified event"
    }
