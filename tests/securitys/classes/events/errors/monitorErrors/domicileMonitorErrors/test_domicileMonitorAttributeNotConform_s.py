"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorAttributeNotConform
    target = DomicileMonitorTarget()