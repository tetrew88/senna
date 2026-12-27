"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.systemExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemExpiredError
    target = SystemTarget()
