"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorLifeCycleEvents.domicileMonitorCloned import *
from tests.commons.commonOperationTests_u import *

class Test_domicileMonitorCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = DomicileMonitorCloned
    target = DomicileMonitorTarget()
    mothers = (MonitorCloned, DomicileMonitorLifeCycleEvent)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "domicileMonitorLifeCycleEvent",
        "event": "domicile monitor cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor cloned event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor cloned event"
    }