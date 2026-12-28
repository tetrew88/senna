"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationTagsEvents.applicationTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationTagRemoved
    target = ApplicationTarget()
    mothers = (ApplicationTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "applicationTagsEvent",
        "event": "application tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application tag removed event",
        "classDescription": "class contained all basic information/functinality of an application tag removed event"
    }
