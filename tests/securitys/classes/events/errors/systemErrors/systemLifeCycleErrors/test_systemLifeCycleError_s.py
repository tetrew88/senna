"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.systemLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemLifeCycleError
    target = SystemTarget()
