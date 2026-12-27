"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processOperationErrors.invalidProcessCommand import *
from tests.commons.commonTargetEventTests_u import *

class Test_invalidProcessCommand_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InvalidProcessCommand

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InvalidProcessCommand
    target = ProcessTarget()
    mothers = (ProcessOperationError,)
    defaultValues = {
        "processAction": "start",
        "eventType": "processOperationError",
        "event": "invalid process command",
        "eventCode": 400,
        "eventLevel": 2,
        "description": "instance of invalid process command error",
        "classDescription": "class contained all basic information/functinality of an invalid process command error"
    }
