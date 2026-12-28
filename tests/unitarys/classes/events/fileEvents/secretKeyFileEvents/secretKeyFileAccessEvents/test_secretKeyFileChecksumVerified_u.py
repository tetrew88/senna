"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileAccessEvents.secretKeyFileChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_secretKeyFileChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = SecretKeyFileChecksumVerified
    target = SecretKeyFileTarget()
    mothers = (FileChecksumVerified, SecretKeyFileAccessEvent)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "secretKeyFileAccessEvent",
        "event": "secret key file checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file checksum verified event",
        "classDescription": "class contained all basic information/functinality of a secret key file checksum verified event"
    }
