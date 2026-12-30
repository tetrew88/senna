"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorLifeCycleEvents.domicileMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorTimeToLiveResetted
    target = DomicileMonitorTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (MonitorTimeToLiveResetted, DomicileMonitorTimeToLiveUpdated)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "domicileMonitorLifeCycleEvent",
        "event": "domicile monitor time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor time to live resetted event"
    }