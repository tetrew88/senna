"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorMetadataErrors.failedUpdateDomicileMonitorSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateDomicileMonitorSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateDomicileMonitorSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateDomicileMonitorSourceName
    target = DomicileMonitorTarget()
    mothers = (FailedUpdateMonitorSourceName, DomicileMonitorMetadataError)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "domicileMonitorMetadataError",
        "event": "failed update domicile monitor source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update domicile monitor source name error",
        "classDescription": "class contained all basic information/functinality of a failed update domicile monitor source name error"
    }