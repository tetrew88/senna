"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationOperationEvents.applicationOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationOperationEvent
    target = ApplicationTarget()
    mothers = (ApplicationEvent,)
    defaultValues = {
        "applicationAction": "",
        "eventType": "applicationOperationEvent",
        "event": "application operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application operation event",
        "classDescription": "class contained all basic information/functinality of all application operation event of the core"
    }
