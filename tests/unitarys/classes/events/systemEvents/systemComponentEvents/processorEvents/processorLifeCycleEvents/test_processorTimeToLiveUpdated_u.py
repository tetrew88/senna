"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorTimeToLiveUpdated
    target = ProcessorTarget()
    mothers = (SystemComponentTimeToLiveUpdated, ProcessorLifeCycleEvent)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "processorLifeCycleEvent",
        "event": "processor time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor time to live updated event",
        "classDescription": "class contained all basic information/functinality of a processor time to live updated event"
    }
