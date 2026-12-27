"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.monitorPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorPriorityError
    target = MonitorTarget()
