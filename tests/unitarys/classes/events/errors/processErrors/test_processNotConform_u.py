"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_processNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessNotConform
    target = ProcessTarget()
    mothers = (ClassNotConform, ProcessError)
    defaultValues = {
        "eventType": "processError",
        "event": "process not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of process not conform error",
        "classDescription": "class contained all basic information/functinality of a process not conform error"
    }
