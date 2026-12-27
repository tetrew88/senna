"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.monitorActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorActiveError
    target = MonitorTarget()
