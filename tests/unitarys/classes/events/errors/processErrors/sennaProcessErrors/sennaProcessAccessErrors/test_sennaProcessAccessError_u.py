"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessAccessErrors.sennaProcessAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessAccessError
    target = SennaProcessTarget()
    mothers = (ProcessAccessError, SennaProcessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "sennaProcessAccessError",
        "event": "senna process access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of senna process access error",
        "classDescription": "class contained all basic information/functinality of all senna process access error of the core"
    }
