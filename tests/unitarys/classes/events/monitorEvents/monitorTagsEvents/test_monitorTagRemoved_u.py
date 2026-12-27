"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorTagsEvents.monitorTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorTagRemoved
    target = MonitorTarget()
    mothers = (MonitorTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "monitorTagsEvent",
        "event": "monitor tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor tag removed event",
        "classDescription": "class contained all basic information/functinality of a monitor tag removed event"
    }
