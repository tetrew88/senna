"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.processorStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorStateError
    target = ProcessorTarget()
    mothers = (SystemComponentStateError, ProcessorError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "processorStateError",
        "event": "processor state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor state error",
        "classDescription": "class contained all basic information/functinality of a processor state error"
    }
