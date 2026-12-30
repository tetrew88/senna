"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorMetadataEvents.domicileMonitorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorDescriptionUpdated
    target = DomicileMonitorTarget()
    mothers = (MonitorDescriptionUpdated, DomicileMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "domicileMonitorMetadataEvent",
        "event": "domicile monitor description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor description updated event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor description updated event"
    }