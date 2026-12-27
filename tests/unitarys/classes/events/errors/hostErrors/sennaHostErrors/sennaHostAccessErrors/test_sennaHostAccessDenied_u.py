"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostAccessErrors.sennaHostAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostAccessDenied
    target = SennaHostTarget()
    mothers = (HostAccessDenied, SennaHostAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "sennaHostAccessError",
        "event": "senna host access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of senna host access denied error",
        "classDescription": "class contained all basic information/functinality of a senna host access denied error"
    }
