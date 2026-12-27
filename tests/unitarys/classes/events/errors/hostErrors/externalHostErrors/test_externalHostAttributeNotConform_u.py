"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostAttributeNotConform
    target = ExternalHostTarget()
    mothers = (HostAttributeNotConform, ExternalHostError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "externalHostError",
        "event": "external host attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of external host attribute not conform error",
        "classDescription": "class contained all basic information/functinality of an external host attribute not conform error"
    }
