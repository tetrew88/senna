"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processOperationErrors.processNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_processNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessNotFound
    target = ProcessTarget()
    mothers = (ProcessOperationError,)
    defaultValues = {
        "processAction": "",
        "eventType": "processOperationError",
        "event": "process not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of process not found error",
        "classDescription": "class contained all basic information/functinality of a process not found error"
    }
