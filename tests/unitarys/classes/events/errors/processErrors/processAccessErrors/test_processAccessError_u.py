"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processAccessErrors.processAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessAccessError
    target = ProcessTarget()
    mothers = (ClassAccessError, ProcessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "processAccessError",
        "event": "process access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of process access error",
        "classDescription": "class contained all basic information/functinality of all process access error of the core"
    }
