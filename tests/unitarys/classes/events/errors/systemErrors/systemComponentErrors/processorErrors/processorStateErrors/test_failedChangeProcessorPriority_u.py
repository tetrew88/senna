"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.failedChangeProcessorPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeProcessorPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeProcessorPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeProcessorPriority
    target = ProcessorTarget()
    mothers = (FailedChangeSystemComponentPriority, ProcessorStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "processorStateError",
        "event": "failed change processor priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change processor priority error",
        "classDescription": "class contained all basic information/functinality of a failed change processor priority error"
    }
