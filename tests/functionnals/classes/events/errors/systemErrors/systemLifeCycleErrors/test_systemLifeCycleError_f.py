"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.systemLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemLifeCycleError
    target = SystemTarget()
