"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStorageEvents.processorStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorStorageEvent
    target = ProcessorTarget()
    mothers = (SystemComponentStorageEvent, ProcessorEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "processorStorageEvent",
        "event": "processor storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor storage event",
        "classDescription": "class contained all basic information/functinality of a processor storage event"
    }
