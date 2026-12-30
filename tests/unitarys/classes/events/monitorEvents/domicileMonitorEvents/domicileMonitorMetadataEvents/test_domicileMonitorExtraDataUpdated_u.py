"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorMetadataEvents.domicileMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorExtraDataUpdated
    target = DomicileMonitorTarget()
    mothers = (MonitorExtraDataUpdated, DomicileMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "domicileMonitorMetadataEvent",
        "event": "domicile monitor extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor extra data updated event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor extra data updated event"
    }