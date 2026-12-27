"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorCloned import *
from tests.commons.commonOperationTests_u import *

class Test_processorCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the ProcessorCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = ProcessorCloned
    target = ProcessorTarget()
    mothers = (SystemComponentCloned, ProcessorLifeCycleEvent)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "processorLifeCycleEvent",
        "event": "processor cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor cloned event",
        "classDescription": "class contained all basic information/functinality of a processor cloned event"
    }
