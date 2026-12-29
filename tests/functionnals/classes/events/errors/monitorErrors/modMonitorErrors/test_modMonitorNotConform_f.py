"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorNotConform
    target = ModMonitorTarget()
