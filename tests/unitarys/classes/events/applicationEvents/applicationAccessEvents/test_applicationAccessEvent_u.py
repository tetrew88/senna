"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationAccessEvents.applicationAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationAccessEvent
    target = ApplicationTarget()
    mothers = (ClassAccessEvent, ApplicationEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "applicationAccessEvent",
        "event": "application access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application access event",
        "classDescription": "class contained all basic information/functinality of an application access event"
    }
