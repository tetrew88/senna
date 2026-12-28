"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationLifeCycleEvents.applicationLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationLifeCycleEvent
    target = ApplicationTarget()
    mothers = (ClassLifeCycleEvent, ApplicationEvent)
    defaultValues = {
        "eventType": "applicationLifeCycleEvent",
        "event": "application life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application life cycle event",
        "classDescription": "class contained all basic information/functinality of an application life cycle event"
    }
