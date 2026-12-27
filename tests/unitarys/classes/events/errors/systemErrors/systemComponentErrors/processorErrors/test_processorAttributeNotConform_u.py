"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorAttributeNotConform
    target = ProcessorTarget()
    mothers = (SystemComponentAttributeNotConform, ProcessorError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "processorError",
        "event": "processor attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of processor attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a processor attribute not conform error"
    }
