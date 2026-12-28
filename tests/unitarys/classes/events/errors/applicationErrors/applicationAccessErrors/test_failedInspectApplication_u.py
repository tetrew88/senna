"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationAccessErrors.failedInspectApplication import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectApplication_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectApplication

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectApplication
    target = ApplicationTarget()
    mothers = (ApplicationAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "applicationAccessError",
        "event": "failed inspect application",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect application error",
        "classDescription": "class contained all basic information/functinality of a failed inspect application error"
    }
