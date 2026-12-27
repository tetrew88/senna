"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorAttributeNotConform
    target = SystemMonitorTarget()
