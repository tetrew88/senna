"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileAccessEvents.domicileChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_domicileChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the DomicileChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = DomicileChecksumVerified
    target = DomicileTarget()
    mothers = (DomicileAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "domicileAccessEvent",
        "event": "domicile checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile checksum verified event",
        "classDescription": "class contained all basic information/functinality of a domicile checksum verified event"
    }