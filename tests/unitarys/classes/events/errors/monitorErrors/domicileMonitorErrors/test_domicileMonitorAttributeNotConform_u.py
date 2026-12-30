"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorAttributeNotConform
    target = DomicileMonitorTarget()
    mothers = (MonitorAttributeNotConform, DomicileMonitorError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "domicileMonitorError",
        "event": "domicile monitor attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of domicile monitor attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a domicile monitor attribute not conform error"
    }