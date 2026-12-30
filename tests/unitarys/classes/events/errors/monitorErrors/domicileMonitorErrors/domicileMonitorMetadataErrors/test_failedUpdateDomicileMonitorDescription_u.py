"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorMetadataErrors.failedUpdateDomicileMonitorDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateDomicileMonitorDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateDomicileMonitorDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateDomicileMonitorDescription
    target = DomicileMonitorTarget()
    mothers = (FailedUpdateMonitorDescription, DomicileMonitorMetadataError)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "domicileMonitorMetadataError",
        "event": "failed update domicile monitor description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update domicile monitor description error",
        "classDescription": "class contained all basic information/functinality of a failed update domicile monitor description error"
    }