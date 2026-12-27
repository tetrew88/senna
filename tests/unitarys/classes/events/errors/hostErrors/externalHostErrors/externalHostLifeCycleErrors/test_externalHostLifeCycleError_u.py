"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostLifeCycleErrors.externalHostLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostLifeCycleError
    target = ExternalHostTarget()
    mothers = (HostLifeCycleError, ExternalHostError)
    defaultValues = {
        "eventType": "externalHostLifeCycleError",
        "event": "external host life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of external host life cycle error",
        "classDescription": "class contained all basic information/functinality of all external host life cycle error of the core"
    }
