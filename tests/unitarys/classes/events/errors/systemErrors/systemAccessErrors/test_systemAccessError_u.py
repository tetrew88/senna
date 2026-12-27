"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemAccessErrors.systemAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemAccessError
    target = SystemTarget()
    mothers = (ClassAccessError, SystemError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "systemAccessError",
        "event": "system access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of system access error",
        "classDescription": "class contained all basic information/functinality of all system access error of the core"
    }
