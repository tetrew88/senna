"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationEvent
    target = ApplicationTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "applicationEvent",
        "event": "application event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application event",
        "classDescription": "class contained all basic information/functinality of all application event of the core"
    }
