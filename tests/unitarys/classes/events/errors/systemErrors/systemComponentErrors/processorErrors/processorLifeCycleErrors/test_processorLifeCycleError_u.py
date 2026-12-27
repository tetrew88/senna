"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.processorLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorLifeCycleError
    target = ProcessorTarget()
    mothers = (SystemComponentLifeCycleError, ProcessorError)
    defaultValues = {
        "eventType": "processorLifeCycleError",
        "event": "processor life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of processor life cycle error",
        "classDescription": "class contained all basic information/functinality of a processor life cycle error"
    }
