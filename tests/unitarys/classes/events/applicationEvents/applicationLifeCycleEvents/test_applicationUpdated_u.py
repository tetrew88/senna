"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationLifeCycleEvents.applicationUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationUpdated
    target = ApplicationTarget()
    mothers = (ApplicationLifeCycleEvent,)
    defaultValues = {
        "eventType": "applicationLifeCycleEvent",
        "event": "application updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application updated event",
        "classDescription": "class contained all basic information/functinality of an application updated event"
    }
