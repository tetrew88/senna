"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.failedChangeProcessorState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeProcessorState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeProcessorState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeProcessorState
    target = ProcessorTarget()
    mothers = (FailedChangeSystemComponentState, ProcessorStateError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "processorStateError",
        "event": "failed change processor state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change processor state error",
        "classDescription": "class contained all basic information/functinality of a failed change processor state error"
    }
