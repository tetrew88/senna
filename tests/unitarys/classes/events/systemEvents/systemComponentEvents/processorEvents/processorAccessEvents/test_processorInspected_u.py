"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorAccessEvents.processorInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorInspected
    target = ProcessorTarget()
    mothers = (SystemComponentInspected, ProcessorAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "processorAccessEvent",
        "event": "processor inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor inspected event",
        "classDescription": "class contained all basic information/functinality of a processor inspected event"
    }
