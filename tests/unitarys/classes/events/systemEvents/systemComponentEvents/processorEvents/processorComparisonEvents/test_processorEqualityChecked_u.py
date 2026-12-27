"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorComparisonEvents.processorEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_processorEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the ProcessorEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = ProcessorEqualityChecked
    target = ProcessorTarget()
    mothers = (SystemComponentEqualityChecked, ProcessorComparisonEvent)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "processorComparisonEvent",
        "event": "processor equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor equality checked event",
        "classDescription": "class contained all basic information/functinality of a processor equality checked event"
    }
