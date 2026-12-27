"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.failedCreateProcessor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateProcessor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateProcessor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateProcessor
    target = ProcessorTarget()
    mothers = (FailedCreateSystemComponent, ProcessorLifeCycleError)
    defaultValues = {
        "eventType": "processorLifeCycleError",
        "event": "failed create processor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create processor error",
        "classDescription": "class contained all basic information/functinality of a failed create processor error"
    }
