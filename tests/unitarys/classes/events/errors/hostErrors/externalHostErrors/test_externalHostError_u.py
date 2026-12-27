"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostError import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostError
    target = ExternalHostTarget()
    mothers = (ExternalHostEvent, HostError)
    defaultValues = {
        "eventType": "externalHostError",
        "event": "external host error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host error",
        "classDescription": "class contained all basic information/functinality of all external host error of the core"
    }
