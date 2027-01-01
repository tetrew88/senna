"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryAccessEvents.measureHistoryChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_measureHistoryChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = MeasureHistoryChecksumVerified
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "measureHistoryAccessEvent",
        "event": "measure history checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history checksum verified event",
        "classDescription": "class contained all basic information/functinality of a measure history checksum verified event"
    }
