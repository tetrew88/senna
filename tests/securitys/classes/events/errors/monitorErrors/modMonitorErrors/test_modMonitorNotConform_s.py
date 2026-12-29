"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorNotConform
    target = ModMonitorTarget()
