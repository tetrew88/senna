"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostAccessErrors.externalHostAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostAccessDenied
    target = ExternalHostTarget()
    mothers = (HostAccessDenied, ExternalHostAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "externalHostAccessError",
        "event": "external host access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of external host access denied error",
        "classDescription": "class contained all basic information/functinality of an external host access denied error"
    }
