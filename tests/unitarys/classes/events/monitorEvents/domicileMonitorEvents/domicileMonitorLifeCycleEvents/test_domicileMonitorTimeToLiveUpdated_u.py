"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorLifeCycleEvents.domicileMonitorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorTimeToLiveUpdated
    target = DomicileMonitorTarget()
    mothers = (MonitorTimeToLiveUpdated, DomicileMonitorLifeCycleEvent)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "domicileMonitorLifeCycleEvent",
        "event": "domicile monitor time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor time to live updated event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor time to live updated event"
    }