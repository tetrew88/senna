"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modLifeCycleErrors.modLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_modLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModLifeCycleError
    target = ModTarget()
