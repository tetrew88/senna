"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorComparisonErrors.failedCheckProcessorDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckProcessorDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckProcessorDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckProcessorDiff
    target = ProcessorTarget()
    mothers = (FailedCheckSystemComponentDiff, ProcessorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "processorComparisonError",
        "event": "failed check processor diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check processor diff error",
        "classDescription": "class contained all basic information/functinality of a failed check processor diff error"
    }
