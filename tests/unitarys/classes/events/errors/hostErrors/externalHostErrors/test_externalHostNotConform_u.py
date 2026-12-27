"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostNotConform
    target = ExternalHostTarget()
    mothers = (HostNotConform, ExternalHostError)
    defaultValues = {
        "eventType": "externalHostError",
        "event": "external host not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of external host not conform error",
        "classDescription": "class contained all basic information/functinality of an external host not conform error"
    }
