"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.processorExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorExpiredError
    target = ProcessorTarget()
    mothers = (SystemComponentExpiredError, ProcessorLifeCycleError)
    defaultValues = {
        "eventType": "processorLifeCycleError",
        "event": "processor expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of processor expired error",
        "classDescription": "class contained all basic information/functinality of a processor expired error"
    }
