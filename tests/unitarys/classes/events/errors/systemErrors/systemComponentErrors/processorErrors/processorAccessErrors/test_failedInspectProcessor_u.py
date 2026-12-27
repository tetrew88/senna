"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorAccessErrors.failedInspectProcessor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectProcessor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectProcessor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectProcessor
    target = ProcessorTarget()
    mothers = (FailedInspectSystemComponent, ProcessorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "processorAccessError",
        "event": "failed inspect processor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect processor error",
        "classDescription": "class contained all basic information/functinality of a failed inspect processor error"
    }
