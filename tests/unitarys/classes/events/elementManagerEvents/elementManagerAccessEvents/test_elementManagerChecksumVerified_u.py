"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerAccessEvents.elementManagerChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_elementManagerChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = ElementManagerChecksumVerified
    target = ElementManagerTarget()
    mothers = (ElementManagerAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "elementManagerAccessEvent",
        "event": "element manager checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager checksum verified event",
        "classDescription": "class contained all basic information/functinality of an element manager checksum verified event"
    }