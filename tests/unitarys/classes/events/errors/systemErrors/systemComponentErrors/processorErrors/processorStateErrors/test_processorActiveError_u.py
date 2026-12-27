"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.processorActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorActiveError
    target = ProcessorTarget()
    mothers = (SystemComponentActiveError, ProcessorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "processorStateError",
        "event": "processor active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of processor active error",
        "classDescription": "class contained all basic information/functinality of a processor active error"
    }
