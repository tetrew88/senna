"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.processorInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorInactiveError
    target = ProcessorTarget()
    mothers = (SystemComponentInactiveError, ProcessorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "processorStateError",
        "event": "processor inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of processor inactive error",
        "classDescription": "class contained all basic information/functinality of a processor inactive error"
    }
