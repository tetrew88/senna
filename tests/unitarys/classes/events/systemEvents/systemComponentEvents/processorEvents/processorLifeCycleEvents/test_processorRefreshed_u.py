"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorRefreshed import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorRefreshed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorRefreshed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorRefreshed
    target = ProcessorTarget()
    mothers = (SystemComponentRefreshed, ProcessorLifeCycleEvent)
    defaultValues = {
        "eventType": "processorLifeCycleEvent",
        "event": "processor refreshed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor refreshed event",
        "classDescription": "class contained all basic information/functinality of a processor refreshed event"
    }
