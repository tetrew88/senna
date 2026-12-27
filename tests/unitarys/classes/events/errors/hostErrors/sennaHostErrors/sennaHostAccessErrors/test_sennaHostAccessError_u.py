"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostAccessErrors.sennaHostAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostAccessError
    target = SennaHostTarget()
    mothers = (HostAccessError, SennaHostError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "sennaHostAccessError",
        "event": "senna host access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of senna host access error",
        "classDescription": "class contained all basic information/functinality of all senna host access error of the core"
    }
