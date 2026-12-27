"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.processorLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorLockedError
    target = ProcessorTarget()
    mothers = (SystemComponentLockedError, ProcessorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "processorStateError",
        "event": "processor locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of processor locked error",
        "classDescription": "class contained all basic information/functinality of a processor locked error"
    }
