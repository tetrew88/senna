"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorComparisonErrors.failedCheckProcessorEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckProcessorEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckProcessorEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckProcessorEquality
    target = ProcessorTarget()
    mothers = (FailedCheckSystemComponentEquality, ProcessorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "processorComparisonError",
        "event": "failed check processor equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check processor equality error",
        "classDescription": "class contained all basic information/functinality of a failed check processor equality error"
    }
