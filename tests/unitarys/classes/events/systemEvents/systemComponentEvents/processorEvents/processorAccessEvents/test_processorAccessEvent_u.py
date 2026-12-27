"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorAccessEvents.processorAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorAccessEvent
    target = ProcessorTarget()
    mothers = (SystemComponentAccessEvent, ProcessorEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "processorAccessEvent",
        "event": "processor access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor access event",
        "classDescription": "class contained all basic information/functinality of a processor access event"
    }
