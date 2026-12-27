"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorError
    target = ProcessorTarget()
    mothers = (ProcessorEvent, SystemComponentError)
    defaultValues = {
        "eventType": "processorError",
        "event": "processor error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor error",
        "classDescription": "class contained all basic information/functinality of all processor error of the core"
    }
