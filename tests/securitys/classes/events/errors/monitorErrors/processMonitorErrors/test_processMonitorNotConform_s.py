"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorNotConform
    target = ProcessMonitorTarget()
