"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modLifeCycleErrors.modExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_modExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModExpiredError
    target = ModTarget()
