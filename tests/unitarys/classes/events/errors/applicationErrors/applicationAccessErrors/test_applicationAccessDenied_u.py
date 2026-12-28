"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationAccessErrors.applicationAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationAccessDenied
    target = ApplicationTarget()
    mothers = (ApplicationAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "applicationAccessError",
        "event": "application access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of application access denied error",
        "classDescription": "class contained all basic information/functinality of an application access denied error"
    }
