"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.failedResetProcessorTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetProcessorTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetProcessorTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetProcessorTimeToLive
    target = ProcessorTarget()
    mothers = (FailedResetSystemComponentTimeToLive, ProcessorLifeCycleError)
    defaultValues = {
        "eventType": "processorLifeCycleError",
        "event": "failed reset processor time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset processor time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset processor time to live error"
    }
