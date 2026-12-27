"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorAttributeNotConform
    target = MonitorTarget()
