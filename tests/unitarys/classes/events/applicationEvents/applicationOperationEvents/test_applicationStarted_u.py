"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationOperationEvents.applicationStarted import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationStarted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationStarted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationStarted
    target = ApplicationTarget()
    mothers = (ApplicationOperationEvent,)
    defaultValues = {
        "applicationAction": "start",
        "eventType": "applicationOperationEvent",
        "event": "application started",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application started event",
        "classDescription": "class contained all basic information/functinality of an application started event"
    }
