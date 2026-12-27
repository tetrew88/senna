"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorTagsEvents.monitorTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorTagsEvent
    target = MonitorTarget()
    mothers = (ClassTagsEvent, MonitorEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "monitorTagsEvent",
        "event": "monitor tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor tags event",
        "classDescription": "class contained all basic information/functinality of a monitor tags event"
    }
