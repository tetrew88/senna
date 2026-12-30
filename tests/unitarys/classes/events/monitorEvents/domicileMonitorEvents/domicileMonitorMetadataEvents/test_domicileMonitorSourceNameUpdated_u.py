"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorMetadataEvents.domicileMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorSourceNameUpdated
    target = DomicileMonitorTarget()
    mothers = (MonitorSourceNameUpdated, DomicileMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "domicileMonitorMetadataEvent",
        "event": "domicile monitor source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor source name updated event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor source name updated event"
    }