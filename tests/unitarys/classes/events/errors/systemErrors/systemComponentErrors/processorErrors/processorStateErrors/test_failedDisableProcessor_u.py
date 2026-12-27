"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.failedDisableProcessor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableProcessor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableProcessor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableProcessor
    target = ProcessorTarget()
    mothers = (FailedDisableSystemComponent, ProcessorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "processorStateError",
        "event": "failed disable processor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable processor error",
        "classDescription": "class contained all basic information/functinality of a failed disable processor error"
    }
