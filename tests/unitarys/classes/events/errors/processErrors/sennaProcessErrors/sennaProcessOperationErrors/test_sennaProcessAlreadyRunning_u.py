"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.sennaProcessAlreadyRunning import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessAlreadyRunning_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessAlreadyRunning

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessAlreadyRunning
    target = SennaProcessTarget()
    mothers = (ProcessAlreadyRunning, SennaProcessOperationError)
    defaultValues = {
        "processAction": "start",
        "eventType": "sennaProcessOperationError",
        "event": "senna process already running",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of senna process already running error",
        "classDescription": "class contained all basic information/functinality of a senna process already running error"
    }
