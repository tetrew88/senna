"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStorageEvents.processorRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorRegistered
    target = ProcessorTarget()
    mothers = (SystemComponentRegistered, ProcessorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "processorStorageEvent",
        "event": "processor registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor registered event",
        "classDescription": "class contained all basic information/functinality of a processor registered event"
    }
