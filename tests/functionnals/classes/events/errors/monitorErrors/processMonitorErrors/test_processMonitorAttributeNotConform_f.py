"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorAttributeNotConform
    target = ProcessMonitorTarget()
