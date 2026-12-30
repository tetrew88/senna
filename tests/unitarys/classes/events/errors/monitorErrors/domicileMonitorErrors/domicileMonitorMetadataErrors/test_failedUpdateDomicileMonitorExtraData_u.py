"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorMetadataErrors.failedUpdateDomicileMonitorExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateDomicileMonitorExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateDomicileMonitorExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateDomicileMonitorExtraData
    target = DomicileMonitorTarget()
    mothers = (FailedUpdateMonitorExtraData, DomicileMonitorMetadataError)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "domicileMonitorMetadataError",
        "event": "failed update domicile monitor extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update domicile monitor extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update domicile monitor extra data error"
    }