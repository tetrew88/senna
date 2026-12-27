"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostLifeCycleErrors.externalHostExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostExpiredError
    target = ExternalHostTarget()
    mothers = (HostExpiredError, ExternalHostLifeCycleError)
    defaultValues = {
        "eventType": "externalHostLifeCycleError",
        "event": "external host expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of external host expired error",
        "classDescription": "class contained all basic information/functinality of an external host expired error"
    }
