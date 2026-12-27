"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.processorPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorPriorityError
    target = ProcessorTarget()
    mothers = (SystemComponentPriorityError, ProcessorStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "processorStateError",
        "event": "processor priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of processor priority error",
        "classDescription": "class contained all basic information/functinality of a processor priority error"
    }
