"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationOperationEvents.applicationDiscovered import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationDiscovered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationDiscovered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationDiscovered
    target = ApplicationTarget()
    mothers = (ApplicationOperationEvent,)
    defaultValues = {
        "applicationAction": "search",
        "eventType": "applicationOperationEvent",
        "event": "application discovered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application discovered event",
        "classDescription": "class contained all basic information/functinality of an application discovered event"
    }
