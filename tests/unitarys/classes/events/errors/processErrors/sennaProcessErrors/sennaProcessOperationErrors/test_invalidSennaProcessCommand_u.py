"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.invalidSennaProcessCommand import *
from tests.commons.commonTargetEventTests_u import *

class Test_invalidSennaProcessCommand_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InvalidSennaProcessCommand

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InvalidSennaProcessCommand
    target = SennaProcessTarget()
    mothers = (InvalidProcessCommand, SennaProcessOperationError)
    defaultValues = {
        "processAction": "start",
        "eventType": "sennaProcessOperationError",
        "event": "invalid senna process command",
        "eventCode": 400,
        "eventLevel": 2,
        "description": "instance of invalid senna process command error",
        "classDescription": "class contained all basic information/functinality of an invalid senna process command error"
    }
