"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorTimeToLiveResetted
    target = ProcessorTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (SystemComponentTimeToLiveResetted, ProcessorTimeToLiveUpdated)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "processorLifeCycleEvent",
        "event": "processor time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a processor time to live resetted event"
    }
