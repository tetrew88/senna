"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processOperationErrors.processOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessOperationError
    target = ProcessTarget()
    mothers = (ProcessOperationEvent, ProcessError)
    defaultValues = {
        "processAction": "",
        "eventType": "processOperationError",
        "event": "process operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process operation error",
        "classDescription": "class contained all basic information/functinality of all process operation error of the core"
    }
