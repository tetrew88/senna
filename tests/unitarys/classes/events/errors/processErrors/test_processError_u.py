"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessError
    target = ProcessTarget()
    mothers = (ProcessEvent, ClassError)
    defaultValues = {
        "eventType": "processError",
        "event": "process error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process error",
        "classDescription": "class contained all basic information/functinality of all process error of the core"
    }
