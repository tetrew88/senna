"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageAccessEvents.elementStorageChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_elementStorageChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = ElementStorageChecksumVerified
    target = ElementStorageTarget()
    mothers = (ElementStorageAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "elementStorageAccessEvent",
        "event": "element storage checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage checksum verified event",
        "classDescription": "class contained all basic information/functinality of an element storage checksum verified event"
    }