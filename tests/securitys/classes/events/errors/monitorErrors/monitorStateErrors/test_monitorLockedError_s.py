"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.monitorLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorLockedError
    target = MonitorTarget()
