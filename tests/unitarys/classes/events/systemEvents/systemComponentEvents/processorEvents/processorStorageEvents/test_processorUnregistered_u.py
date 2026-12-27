"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStorageEvents.processorUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorUnregistered
    target = ProcessorTarget()
    mothers = (SystemComponentUnregistered, ProcessorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "processorStorageEvent",
        "event": "processor unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor unregistered event",
        "classDescription": "class contained all basic information/functinality of a processor unregistered event"
    }
