"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorComparisonEvents.processorDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_processorDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the ProcessorDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = ProcessorDiffChecked
    target = ProcessorTarget()
    mothers = (SystemComponentDiffChecked, ProcessorComparisonEvent)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "processorComparisonEvent",
        "event": "processor diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor diff checked event",
        "classDescription": "class contained all basic information/functinality of a processor diff checked event"
    }
