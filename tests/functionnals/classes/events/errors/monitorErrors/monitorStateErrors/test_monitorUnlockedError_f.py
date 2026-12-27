"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.monitorUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorUnlockedError
    target = MonitorTarget()
