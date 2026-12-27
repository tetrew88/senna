"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorCreated
    target = ProcessorTarget()
    mothers = (SystemComponentCreated, ProcessorLifeCycleEvent)
    defaultValues = {
        "eventType": "processorLifeCycleEvent",
        "event": "processor created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor created event",
        "classDescription": "class contained all basic information/functinality of a processor created event"
    }
