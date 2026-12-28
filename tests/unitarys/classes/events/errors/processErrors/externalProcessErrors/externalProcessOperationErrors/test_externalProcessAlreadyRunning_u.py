"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessOperationErrors.externalProcessAlreadyRunning import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessAlreadyRunning_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessAlreadyRunning

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessAlreadyRunning
    target = ExternalProcessTarget()
    mothers = (ProcessAlreadyRunning, ExternalProcessOperationError)
    defaultValues = {
        "processAction": "start",
        "eventType": "externalProcessOperationError",
        "event": "external process already running",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of external process already running error",
        "classDescription": "class contained all basic information/functinality of an external process already running error"
    }
