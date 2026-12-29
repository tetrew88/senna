"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorAttributeNotConform
    target = ApplicationMonitorTarget()
