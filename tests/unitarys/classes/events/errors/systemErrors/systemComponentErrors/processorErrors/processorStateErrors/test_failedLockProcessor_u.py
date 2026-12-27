"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.failedLockProcessor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockProcessor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockProcessor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockProcessor
    target = ProcessorTarget()
    mothers = (FailedLockSystemComponent, ProcessorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "processorStateError",
        "event": "failed lock processor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock processor error",
        "classDescription": "class contained all basic information/functinality of a failed lock processor error"
    }
