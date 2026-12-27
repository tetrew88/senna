"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorAccessErrors.invalidProcessorChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidProcessorChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidProcessorChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidProcessorChecksum
    target = ProcessorTarget()
    mothers = (InvalidSystemComponentChecksum, ProcessorAccessError)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "processorAccessError",
        "event": "invalid processor checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid processor checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid processor checksum error"
    }
