"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationTagsEvents.applicationTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationTagsEvent
    target = ApplicationTarget()
    mothers = (ClassTagsEvent, ApplicationEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "applicationTagsEvent",
        "event": "application tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application tags event",
        "classDescription": "class contained all basic information/functinality of an application tags event"
    }
