"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorAttributeNotConform
    target = ApplicationMonitorTarget()
