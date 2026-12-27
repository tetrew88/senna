"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.failedUpdateProcessor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProcessor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProcessor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProcessor
    target = ProcessorTarget()
    mothers = (FailedUpdateSystemComponent, ProcessorLifeCycleError)
    defaultValues = {
        "eventType": "processorLifeCycleError",
        "event": "failed update processor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update processor error",
        "classDescription": "class contained all basic information/functinality of a failed update processor error"
    }
