"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessLifeCycleErrors.externalProcessExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessExpiredError
    target = ExternalProcessTarget()
    mothers = (ProcessExpiredError, ExternalProcessLifeCycleError)
    defaultValues = {
        "eventType": "externalProcessLifeCycleError",
        "event": "external process expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of external process expired error",
        "classDescription": "class contained all basic information/functinality of an external process expired error"
    }
