"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.processorUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorUnlockedError
    target = ProcessorTarget()
    mothers = (SystemComponentUnlockedError, ProcessorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "processorStateError",
        "event": "processor unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of processor unlocked error",
        "classDescription": "class contained all basic information/functinality of a processor unlocked error"
    }
