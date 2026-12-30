"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorAttributeNotConform
    target = DomicileMonitorTarget()