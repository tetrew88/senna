"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorModificationDenied
    target = ProcessorTarget()
    mothers = (SystemComponentModificationDenied, ProcessorStateEvent)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "processorStateEvent",
        "event": "processor modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of processor modification denied event",
        "classDescription": "class contained all basic information/functinality of a processor modification denied event"
    }
