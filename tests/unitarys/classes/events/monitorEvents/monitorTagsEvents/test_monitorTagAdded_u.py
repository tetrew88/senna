"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorTagsEvents.monitorTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorTagAdded
    target = MonitorTarget()
    mothers = (MonitorTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "monitorTagsEvent",
        "event": "monitor tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor tag added event",
        "classDescription": "class contained all basic information/functinality of a monitor tag added event"
    }
