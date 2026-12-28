"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationTagsEvents.applicationTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationTagAdded
    target = ApplicationTarget()
    mothers = (ApplicationTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "applicationTagsEvent",
        "event": "application tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application tag added event",
        "classDescription": "class contained all basic information/functinality of an application tag added event"
    }
