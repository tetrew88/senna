"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessAttributeNotConform
    target = ExternalProcessTarget()
    mothers = (ProcessAttributeNotConform, ExternalProcessError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "externalProcessError",
        "event": "external process attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of external process attribute not conform error",
        "classDescription": "class contained all basic information/functinality of an external process attribute not conform error"
    }
