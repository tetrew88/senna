"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStorageEvents.processorSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorSaved
    target = ProcessorTarget()
    mothers = (SystemComponentSaved, ProcessorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "processorStorageEvent",
        "event": "processor saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor saved event",
        "classDescription": "class contained all basic information/functinality of a processor saved event"
    }
