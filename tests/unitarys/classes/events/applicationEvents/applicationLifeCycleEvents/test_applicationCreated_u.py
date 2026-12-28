"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationLifeCycleEvents.applicationCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationCreated
    target = ApplicationTarget()
    mothers = (ApplicationLifeCycleEvent,)
    defaultValues = {
        "eventType": "applicationLifeCycleEvent",
        "event": "application created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application created event",
        "classDescription": "class contained all basic information/functinality of an application created event"
    }
