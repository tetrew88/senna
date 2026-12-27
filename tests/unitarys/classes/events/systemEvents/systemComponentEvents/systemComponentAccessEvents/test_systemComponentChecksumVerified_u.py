"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentAccessEvents.systemComponentChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_systemComponentChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = SystemComponentChecksumVerified
    target = SystemComponentTarget()
    mothers = (SystemComponentAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "systemComponentAccessEvent",
        "event": "system component checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component checksum verified event",
        "classDescription": "class contained all basic information/functinality of a system component checksum verified event"
    }
