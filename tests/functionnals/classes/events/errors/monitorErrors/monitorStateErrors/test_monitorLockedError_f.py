"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.monitorLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorLockedError
    target = MonitorTarget()
