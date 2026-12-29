"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorAttributeNotConform
    target = ModMonitorTarget()
