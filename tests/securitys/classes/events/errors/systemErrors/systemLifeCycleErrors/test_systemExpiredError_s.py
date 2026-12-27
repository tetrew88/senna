"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.systemExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemExpiredError
    target = SystemTarget()
