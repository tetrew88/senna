"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.failedCloneProcessor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneProcessor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneProcessor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneProcessor
    target = ProcessorTarget()
    mothers = (FailedCloneSystemComponent, ProcessorLifeCycleError)
    defaultValues = {
        "eventType": "processorLifeCycleError",
        "event": "failed clone processor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone processor error",
        "classDescription": "class contained all basic information/functinality of a failed clone processor error"
    }
