"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorMetadataEvents.domicileMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorIdentityUpdated
    target = DomicileMonitorTarget()
    mothers = (MonitorIdentityUpdated, DomicileMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "domicileMonitorMetadataEvent",
        "event": "domicile monitor identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor identity updated event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor identity updated event"
    }