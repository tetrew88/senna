"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorNotConform
    target = MonitorTarget()
