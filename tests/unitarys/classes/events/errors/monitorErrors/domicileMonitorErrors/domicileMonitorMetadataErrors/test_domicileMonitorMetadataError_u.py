"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorMetadataErrors.domicileMonitorMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorMetadataError
    target = DomicileMonitorTarget()
    mothers = (MonitorMetadataError, DomicileMonitorError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "domicileMonitorMetadataError",
        "event": "domicile monitor metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of domicile monitor metadata error",
        "classDescription": "class contained all basic information/functinality of a domicile monitor metadata error"
    }