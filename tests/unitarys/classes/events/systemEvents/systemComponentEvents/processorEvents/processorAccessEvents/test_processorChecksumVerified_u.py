"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorAccessEvents.processorChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_processorChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the ProcessorChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = ProcessorChecksumVerified
    target = ProcessorTarget()
    mothers = (SystemComponentChecksumVerified, ProcessorAccessEvent)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "processorAccessEvent",
        "event": "processor checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor checksum verified event",
        "classDescription": "class contained all basic information/functinality of a processor checksum verified event"
    }
