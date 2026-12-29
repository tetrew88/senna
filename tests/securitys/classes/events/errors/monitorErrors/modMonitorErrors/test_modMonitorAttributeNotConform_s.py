"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorAttributeNotConform
    target = ModMonitorTarget()
