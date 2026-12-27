"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemAccessErrors.failedInspectSystem import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectSystem_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectSystem

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectSystem
    target = SystemTarget()
