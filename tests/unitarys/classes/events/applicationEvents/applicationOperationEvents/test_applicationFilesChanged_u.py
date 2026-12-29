"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationOperationEvents.applicationFilesChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationFilesChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationFilesChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationFilesChanged
    target = ApplicationTarget()
    mothers = (ApplicationOperationEvent,)
    defaultValues = {
        "applicationAction": "check",
        "eventType": "applicationOperationEvent",
        "event": "application files changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application files changed event",
        "classDescription": "class contained all basic information/functinality of an application files changed event"
    }
