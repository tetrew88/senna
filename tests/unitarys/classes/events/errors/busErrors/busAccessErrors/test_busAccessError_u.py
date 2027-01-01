"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busAccessErrors.busAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_busAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusAccessError
    target = BusTarget()
    mothers = (ClassAccessError, BusError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "busAccessError",
        "event": "bus access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of bus access error",
        "classDescription": "class contained all basic information/functinality of all bus access error of the core"
    }
