"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorTagsErrors.failedRemoveDomicileMonitorTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveDomicileMonitorTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveDomicileMonitorTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveDomicileMonitorTag
    target = DomicileMonitorTarget()
    mothers = (FailedRemoveMonitorTag, DomicileMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "domicileMonitorTagsError",
        "event": "failed remove domicile monitor tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove domicile monitor tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove domicile monitor tag error"
    }