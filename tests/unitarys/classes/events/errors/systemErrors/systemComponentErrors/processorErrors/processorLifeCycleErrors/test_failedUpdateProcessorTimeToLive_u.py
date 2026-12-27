"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.failedUpdateProcessorTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProcessorTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProcessorTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProcessorTimeToLive
    target = ProcessorTarget()
    mothers = (FailedUpdateSystemComponentTimeToLive, ProcessorLifeCycleError)
    defaultValues = {
        "eventType": "processorLifeCycleError",
        "event": "failed update processor time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update processor time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update processor time to live error"
    }
