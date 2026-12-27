"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentAccessErrors.systemComponentAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentAccessError
    target = SystemComponentTarget()
    mothers = (ClassAccessError, SystemComponentError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "systemComponentAccessError",
        "event": "system component access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of system component access error",
        "classDescription": "class contained all basic information/functinality of all system component access error of the core"
    }
