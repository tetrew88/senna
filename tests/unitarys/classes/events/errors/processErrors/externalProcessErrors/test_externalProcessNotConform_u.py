"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessNotConform
    target = ExternalProcessTarget()
    mothers = (ProcessNotConform, ExternalProcessError)
    defaultValues = {
        "eventType": "externalProcessError",
        "event": "external process not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of external process not conform error",
        "classDescription": "class contained all basic information/functinality of an external process not conform error"
    }
