"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorAccessErrors.monitorAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorAccessError
    target = MonitorTarget()
