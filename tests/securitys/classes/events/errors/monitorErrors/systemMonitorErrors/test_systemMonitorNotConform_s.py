"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorNotConform
    target = SystemMonitorTarget()
