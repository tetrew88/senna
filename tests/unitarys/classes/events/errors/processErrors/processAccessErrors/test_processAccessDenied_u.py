"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processAccessErrors.processAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_processAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessAccessDenied
    target = ProcessTarget()
    mothers = (ProcessAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "processAccessError",
        "event": "process access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of process access denied error",
        "classDescription": "class contained all basic information/functinality of a process access denied error"
    }
