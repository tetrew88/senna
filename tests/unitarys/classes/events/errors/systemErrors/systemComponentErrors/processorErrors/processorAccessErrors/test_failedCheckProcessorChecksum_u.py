"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorAccessErrors.failedCheckProcessorChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckProcessorChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckProcessorChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckProcessorChecksum
    target = ProcessorTarget()
    mothers = (FailedCheckSystemComponentChecksum, ProcessorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "processorAccessError",
        "event": "failed check processor checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check processor checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check processor checksum error"
    }
