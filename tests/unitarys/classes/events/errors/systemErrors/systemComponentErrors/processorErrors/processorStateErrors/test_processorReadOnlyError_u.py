"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.processorReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorReadOnlyError
    target = ProcessorTarget()
    mothers = (SystemComponentReadOnlyError, ProcessorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "processorStateError",
        "event": "processor read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of processor read only error",
        "classDescription": "class contained all basic information/functinality of a processor read only error"
    }
