"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorTagsErrors.failedAddDomicileMonitorTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddDomicileMonitorTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddDomicileMonitorTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddDomicileMonitorTag
    target = DomicileMonitorTarget()
    mothers = (FailedAddMonitorTag, DomicileMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "domicileMonitorTagsError",
        "event": "failed add domicile monitor tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add domicile monitor tag error",
        "classDescription": "class contained all basic information/functinality of a failed add domicile monitor tag error"
    }