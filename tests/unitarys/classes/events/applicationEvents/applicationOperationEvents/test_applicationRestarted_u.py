"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationOperationEvents.applicationRestarted import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationRestarted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationRestarted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationRestarted
    target = ApplicationTarget()
    mothers = (ApplicationOperationEvent,)
    defaultValues = {
        "applicationAction": "restart",
        "eventType": "applicationOperationEvent",
        "event": "application restarted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application restarted event",
        "classDescription": "class contained all basic information/functinality of an application restarted event"
    }
