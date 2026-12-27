"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorComparisonErrors.processorComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_processorComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ProcessorComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ProcessorComparisonError
    target = ProcessorTarget()
    mothers = (SystemComponentComparisonError, ProcessorError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "processorComparisonError",
        "event": "processor comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of processor comparison error",
        "classDescription": "class contained all basic information/functinality of a processor comparison error"
    }
