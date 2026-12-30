"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorNotConform
    target = DomicileMonitorTarget()
    mothers = (MonitorNotConform, DomicileMonitorError)
    defaultValues = {
        "eventType": "domicileMonitorError",
        "event": "domicile monitor not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of domicile monitor not conform error",
        "classDescription": "class contained all basic information/functinality of a domicile monitor not conform error"
    }