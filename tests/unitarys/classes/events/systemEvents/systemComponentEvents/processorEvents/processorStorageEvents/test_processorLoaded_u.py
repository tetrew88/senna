"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStorageEvents.processorLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorLoaded
    target = ProcessorTarget()
    mothers = (SystemComponentLoaded, ProcessorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "processorStorageEvent",
        "event": "processor loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor loaded event",
        "classDescription": "class contained all basic information/functinality of a processor loaded event"
    }
