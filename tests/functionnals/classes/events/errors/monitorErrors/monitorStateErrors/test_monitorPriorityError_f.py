"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.monitorPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorPriorityError
    target = MonitorTarget()
