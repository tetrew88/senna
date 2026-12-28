"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationTagsEvents.applicationTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationTagsUpdated
    target = ApplicationTarget()
    mothers = (ApplicationTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "applicationTagsEvent",
        "event": "application tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application tags updated event",
        "classDescription": "class contained all basic information/functinality of an application tags updated event"
    }
