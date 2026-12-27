"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorNotConform
    target = ProcessorTarget()
    mothers = (SystemComponentNotConform, ProcessorError)
    defaultValues = {
        "eventType": "processorError",
        "event": "processor not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of processor not conform error",
        "classDescription": "class contained all basic information/functinality of a processor not conform error"
    }
