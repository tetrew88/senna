"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationLifeCycleEvents.applicationExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationExpired
    target = ApplicationTarget()
    mothers = (ApplicationLifeCycleEvent,)
    defaultValues = {
        "eventType": "applicationLifeCycleEvent",
        "event": "application expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application expired event",
        "classDescription": "class contained all basic information/functinality of an application expired event"
    }
