"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorNotConform
    target = SystemMonitorTarget()
