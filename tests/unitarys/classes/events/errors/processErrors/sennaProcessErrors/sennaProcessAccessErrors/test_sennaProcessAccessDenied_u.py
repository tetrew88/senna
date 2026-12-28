"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessAccessErrors.sennaProcessAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessAccessDenied
    target = SennaProcessTarget()
    mothers = (ProcessAccessDenied, SennaProcessAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "sennaProcessAccessError",
        "event": "senna process access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of senna process access denied error",
        "classDescription": "class contained all basic information/functinality of a senna process access denied error"
    }
