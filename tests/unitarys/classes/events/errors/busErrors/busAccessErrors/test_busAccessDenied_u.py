"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busAccessErrors.busAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_busAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusAccessDenied
    target = BusTarget()
    mothers = (BusAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "busAccessError",
        "event": "bus access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of bus access denied error",
        "classDescription": "class contained all basic information/functinality of a bus access denied error"
    }
