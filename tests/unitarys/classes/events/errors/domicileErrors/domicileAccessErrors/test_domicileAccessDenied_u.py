"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileAccessErrors.domicileAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileAccessDenied
    target = DomicileTarget()
    mothers = (DomicileAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "domicileAccessError",
        "event": "domicile access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of domicile access denied error",
        "classDescription": "class contained all basic information/functinality of a domicile access denied error"
    }