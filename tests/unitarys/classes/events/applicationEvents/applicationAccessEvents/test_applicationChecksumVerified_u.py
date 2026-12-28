"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationAccessEvents.applicationChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_applicationChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the ApplicationChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = ApplicationChecksumVerified
    target = ApplicationTarget()
    mothers = (ApplicationAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "applicationAccessEvent",
        "event": "application checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application checksum verified event",
        "classDescription": "class contained all basic information/functinality of an application checksum verified event"
    }
