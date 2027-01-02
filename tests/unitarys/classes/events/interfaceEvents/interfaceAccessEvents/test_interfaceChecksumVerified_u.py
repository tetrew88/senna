"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceAccessEvents.interfaceChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_interfaceChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the InterfaceChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = InterfaceChecksumVerified
    target = InterfaceTarget()
    mothers = (InterfaceAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "interfaceAccessEvent",
        "event": "interface checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface checksum verified event",
        "classDescription": "class contained all basic information/functinality of an interface checksum verified event"
    }
