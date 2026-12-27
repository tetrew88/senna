"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorComparisonErrors.incompatibleProcessorComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleProcessorComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleProcessorComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleProcessorComparison
    target = ProcessorTarget()
    mothers = (IncompatibleSystemComponentComparison, ProcessorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "processorComparisonError",
        "event": "incompatible processor comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible processor comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible processor comparison error"
    }
