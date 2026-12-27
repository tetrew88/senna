"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramAccessEvents.ramChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_ramChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the RamChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = RamChecksumVerified
    target = RamTarget()
    mothers = (SystemStockageChecksumVerified, RamAccessEvent)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "ramAccessEvent",
        "event": "ram checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram checksum verified event",
        "classDescription": "class contained all basic information/functinality of a ram checksum verified event"
    }
