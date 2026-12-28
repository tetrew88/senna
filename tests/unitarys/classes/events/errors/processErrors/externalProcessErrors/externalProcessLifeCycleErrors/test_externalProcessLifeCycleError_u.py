"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessLifeCycleErrors.externalProcessLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessLifeCycleError
    target = ExternalProcessTarget()
    mothers = (ProcessLifeCycleError, ExternalProcessError)
    defaultValues = {
        "eventType": "externalProcessLifeCycleError",
        "event": "external process life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of external process life cycle error",
        "classDescription": "class contained all basic information/functinality of all external process life cycle error of the core"
    }
