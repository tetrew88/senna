"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationOperationEvents.applicationStopped import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationStopped_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationStopped

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationStopped
    target = ApplicationTarget()
    mothers = (ApplicationOperationEvent,)
    defaultValues = {
        "applicationAction": "stop",
        "eventType": "applicationOperationEvent",
        "event": "application stopped",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application stopped event",
        "classDescription": "class contained all basic information/functinality of an application stopped event"
    }
