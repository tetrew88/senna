"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorUpdated
    target = ProcessorTarget()
    mothers = (SystemComponentUpdated, ProcessorLifeCycleEvent)
    defaultValues = {
        "eventType": "processorLifeCycleEvent",
        "event": "processor updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor updated event",
        "classDescription": "class contained all basic information/functinality of a processor updated event"
    }
