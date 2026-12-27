"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_processAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessAttributeNotConform
    target = ProcessTarget()
    mothers = (ClassAttributeNotConform, ProcessError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "processError",
        "event": "process attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of process attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a process attribute not conform error"
    }
