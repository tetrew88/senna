"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileAccessErrors.domicileAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileAccessError
    target = DomicileTarget()
    mothers = (ClassAccessError, DomicileError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "domicileAccessError",
        "event": "domicile access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of domicile access error",
        "classDescription": "class contained all basic information/functinality of all domicile access error of the core"
    }