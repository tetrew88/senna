"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationOperationEvents.applicationRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationRemoved
    target = ApplicationTarget()
    mothers = (ApplicationOperationEvent,)
    defaultValues = {
        "applicationAction": "check",
        "eventType": "applicationOperationEvent",
        "event": "application removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application removed event",
        "classDescription": "class contained all basic information/functinality of an application removed event"
    }
