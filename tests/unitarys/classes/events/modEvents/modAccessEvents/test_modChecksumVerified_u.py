"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modAccessEvents.modChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_modChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the ModChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = ModChecksumVerified
    target = ModTarget()
    mothers = (ModAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "modAccessEvent",
        "event": "mod checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod checksum verified event",
        "classDescription": "class contained all basic information/functinality of a mod checksum verified event"
    }
