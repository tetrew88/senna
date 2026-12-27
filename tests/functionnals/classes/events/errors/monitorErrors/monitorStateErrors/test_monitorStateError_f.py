"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.monitorStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorStateError
    target = MonitorTarget()
