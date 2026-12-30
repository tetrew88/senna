"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorTagsEvents.domicileMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorTagsUpdated
    target = DomicileMonitorTarget()
    mothers = (MonitorTagsUpdated, DomicileMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "domicileMonitorTagsEvent",
        "event": "domicile monitor tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor tags updated event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor tags updated event"
    }