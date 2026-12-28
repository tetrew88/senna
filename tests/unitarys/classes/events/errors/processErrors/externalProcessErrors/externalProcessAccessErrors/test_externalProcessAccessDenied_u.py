"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessAccessErrors.externalProcessAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessAccessDenied
    target = ExternalProcessTarget()
    mothers = (ProcessAccessDenied, ExternalProcessAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "externalProcessAccessError",
        "event": "external process access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of external process access denied error",
        "classDescription": "class contained all basic information/functinality of an external process access denied error"
    }
