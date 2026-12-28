"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationAccessErrors.applicationAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationAccessError
    target = ApplicationTarget()
    mothers = (ClassAccessError, ApplicationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "applicationAccessError",
        "event": "application access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of application access error",
        "classDescription": "class contained all basic information/functinality of all application access error of the core"
    }
