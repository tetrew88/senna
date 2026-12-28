"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessOperationErrors.invalidExternalProcessCommand import *
from tests.commons.commonTargetEventTests_u import *

class Test_invalidExternalProcessCommand_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InvalidExternalProcessCommand

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InvalidExternalProcessCommand
    target = ExternalProcessTarget()
    mothers = (InvalidProcessCommand, ExternalProcessOperationError)
    defaultValues = {
        "processAction": "start",
        "eventType": "externalProcessOperationError",
        "event": "invalid external process command",
        "eventCode": 400,
        "eventLevel": 2,
        "description": "instance of invalid external process command error",
        "classDescription": "class contained all basic information/functinality of an invalid external process command error"
    }
