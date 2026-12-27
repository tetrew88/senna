"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processOperationErrors.processAlreadyRunning import *
from tests.commons.commonTargetEventTests_u import *

class Test_processAlreadyRunning_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessAlreadyRunning

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessAlreadyRunning
    target = ProcessTarget()
    mothers = (ProcessOperationError,)
    defaultValues = {
        "processAction": "start",
        "eventType": "processOperationError",
        "event": "process already running",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of process already running error",
        "classDescription": "class contained all basic information/functinality of a process already running error"
    }
