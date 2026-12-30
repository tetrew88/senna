"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorTagsErrors.failedUpdateDomicileMonitorTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateDomicileMonitorTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateDomicileMonitorTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateDomicileMonitorTags
    target = DomicileMonitorTarget()
    mothers = (FailedUpdateMonitorTags, DomicileMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "domicileMonitorTagsError",
        "event": "failed update domicile monitor tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update domicile monitor tags error",
        "classDescription": "class contained all basic information/functinality of a failed update domicile monitor tags error"
    }