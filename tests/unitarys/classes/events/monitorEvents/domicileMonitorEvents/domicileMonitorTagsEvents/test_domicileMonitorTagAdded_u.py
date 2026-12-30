"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorTagsEvents.domicileMonitorTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorTagAdded
    target = DomicileMonitorTarget()
    mothers = (MonitorTagAdded, DomicileMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "domicileMonitorTagsEvent",
        "event": "domicile monitor tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor tag added event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor tag added event"
    }