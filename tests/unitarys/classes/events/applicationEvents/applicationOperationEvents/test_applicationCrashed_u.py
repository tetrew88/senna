"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationOperationEvents.applicationCrashed import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationCrashed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationCrashed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationCrashed
    target = ApplicationTarget()
    mothers = (ApplicationOperationEvent,)
    defaultValues = {
        "exitCode": 0,
        "applicationAction": "",
        "eventType": "applicationOperationEvent",
        "event": "application crashed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application crashed event",
        "classDescription": "class contained all basic information/functinality of an application crashed event"
    }
