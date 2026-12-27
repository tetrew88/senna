"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorTagsEvents.monitorTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorTagsUpdated
    target = MonitorTarget()
    mothers = (MonitorTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "monitorTagsEvent",
        "event": "monitor tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor tags updated event",
        "classDescription": "class contained all basic information/functinality of a monitor tags updated event"
    }
