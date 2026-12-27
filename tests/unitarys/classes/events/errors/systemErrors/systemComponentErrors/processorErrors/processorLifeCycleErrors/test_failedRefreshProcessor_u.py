"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.failedRefreshProcessor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRefreshProcessor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRefreshProcessor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRefreshProcessor
    target = ProcessorTarget()
    mothers = (FailedRefreshSystemComponent, ProcessorLifeCycleError)
    defaultValues = {
        "eventType": "processorLifeCycleError",
        "event": "failed refresh processor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed refresh processor error",
        "classDescription": "class contained all basic information/functinality of a failed refresh processor error"
    }
