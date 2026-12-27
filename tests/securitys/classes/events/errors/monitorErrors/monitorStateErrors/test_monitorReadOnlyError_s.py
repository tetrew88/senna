"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.monitorReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorReadOnlyError
    target = MonitorTarget()
