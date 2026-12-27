"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostAccessErrors.externalHostAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostAccessError
    target = ExternalHostTarget()
    mothers = (HostAccessError, ExternalHostError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "externalHostAccessError",
        "event": "external host access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of external host access error",
        "classDescription": "class contained all basic information/functinality of all external host access error of the core"
    }
