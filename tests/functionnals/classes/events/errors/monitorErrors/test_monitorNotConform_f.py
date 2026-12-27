"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorNotConform
    target = MonitorTarget()
