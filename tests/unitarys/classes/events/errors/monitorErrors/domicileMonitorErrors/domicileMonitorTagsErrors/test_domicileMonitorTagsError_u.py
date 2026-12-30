"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorTagsErrors.domicileMonitorTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorTagsError
    target = DomicileMonitorTarget()
    mothers = (MonitorTagsError, DomicileMonitorError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "domicileMonitorTagsError",
        "event": "domicile monitor tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of domicile monitor tags error",
        "classDescription": "class contained all basic information/functinality of a domicile monitor tags error"
    }