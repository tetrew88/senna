"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorAccessErrors.monitorAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorAccessDenied
    target = MonitorTarget()
