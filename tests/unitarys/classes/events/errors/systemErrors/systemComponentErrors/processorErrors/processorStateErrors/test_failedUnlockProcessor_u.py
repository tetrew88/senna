"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.failedUnlockProcessor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockProcessor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockProcessor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockProcessor
    target = ProcessorTarget()
    mothers = (FailedUnlockSystemComponent, ProcessorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "processorStateError",
        "event": "failed unlock processor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock processor error",
        "classDescription": "class contained all basic information/functinality of a failed unlock processor error"
    }
