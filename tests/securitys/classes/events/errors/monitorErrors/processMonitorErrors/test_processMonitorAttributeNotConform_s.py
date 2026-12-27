"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorAttributeNotConform
    target = ProcessMonitorTarget()
