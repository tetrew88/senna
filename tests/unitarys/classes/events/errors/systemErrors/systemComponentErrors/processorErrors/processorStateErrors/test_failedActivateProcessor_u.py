"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.failedActivateProcessor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateProcessor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateProcessor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateProcessor
    target = ProcessorTarget()
    mothers = (FailedActivateSystemComponent, ProcessorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "processorStateError",
        "event": "failed activate processor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate processor error",
        "classDescription": "class contained all basic information/functinality of a failed activate processor error"
    }
