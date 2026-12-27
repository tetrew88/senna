"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.monitorReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorReadOnlyError
    target = MonitorTarget()
