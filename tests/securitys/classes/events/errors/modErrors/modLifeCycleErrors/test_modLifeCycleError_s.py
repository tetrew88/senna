"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modLifeCycleErrors.modLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_modLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModLifeCycleError
    target = ModTarget()
