"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classAccessEvents.classChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_classChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the ClassChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = ClassChecksumVerified
    target = MainClassTarget()
    mothers = (ClassAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "classAccessEvent",
        "event": "class checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class checksum verified event",
        "classDescription": "class contained all basic information/functinality of a class checksum verified event"
    }
