"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationOperationEvents.applicationAuthorized import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationAuthorized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationAuthorized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationAuthorized
    target = ApplicationTarget()
    mothers = (ApplicationOperationEvent,)
    defaultValues = {
        "applicationAction": "authorize",
        "eventType": "applicationOperationEvent",
        "event": "application authorized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application authorized event",
        "classDescription": "class contained all basic information/functinality of an application authorized event"
    }
