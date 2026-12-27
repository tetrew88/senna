"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorComparisonEvents.processorComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_processorComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ProcessorComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ProcessorComparisonEvent
    target = ProcessorTarget()
    mothers = (SystemComponentComparisonEvent, ProcessorEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "processorComparisonEvent",
        "event": "processor comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor comparison event",
        "classDescription": "class contained all basic information/functinality of a processor comparison event"
    }
