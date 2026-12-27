"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.failedInitializeProcessor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeProcessor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeProcessor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeProcessor
    target = ProcessorTarget()
    mothers = (FailedInitializeSystemComponent, ProcessorLifeCycleError)
    defaultValues = {
        "eventType": "processorLifeCycleError",
        "event": "failed initialize processor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize processor error",
        "classDescription": "class contained all basic information/functinality of a failed initialize processor error"
    }
