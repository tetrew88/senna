"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorAttributeNotConform
    target = MonitorTarget()
