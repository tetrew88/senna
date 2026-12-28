"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationLifeCycleEvents.applicationInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationInitialized
    target = ApplicationTarget()
    mothers = (ApplicationLifeCycleEvent,)
    defaultValues = {
        "eventType": "applicationLifeCycleEvent",
        "event": "application initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application initialized event",
        "classDescription": "class contained all basic information/functinality of an application initialized event"
    }
