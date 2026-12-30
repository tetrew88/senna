"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorMetadataErrors.failedUpdateDomicileMonitorIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateDomicileMonitorIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateDomicileMonitorIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateDomicileMonitorIdentity
    target = DomicileMonitorTarget()
    mothers = (FailedUpdateMonitorIdentity, DomicileMonitorMetadataError)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "domicileMonitorMetadataError",
        "event": "failed update domicile monitor identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update domicile monitor identity error",
        "classDescription": "class contained all basic information/functinality of a failed update domicile monitor identity error"
    }