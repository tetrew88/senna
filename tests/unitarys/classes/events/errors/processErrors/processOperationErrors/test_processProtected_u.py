"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processOperationErrors.processProtected import *
from tests.commons.commonTargetEventTests_u import *

class Test_processProtected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessProtected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessProtected
    target = ProcessTarget()
    mothers = (ProcessOperationError,)
    defaultValues = {
        "processAction": "",
        "eventType": "processOperationError",
        "event": "process protected",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of process protected error",
        "classDescription": "class contained all basic information/functinality of a process protected error"
    }
