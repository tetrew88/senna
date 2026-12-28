"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessAccessErrors.externalProcessAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessAccessError
    target = ExternalProcessTarget()
    mothers = (ProcessAccessError, ExternalProcessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "externalProcessAccessError",
        "event": "external process access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of external process access error",
        "classDescription": "class contained all basic information/functinality of all external process access error of the core"
    }
