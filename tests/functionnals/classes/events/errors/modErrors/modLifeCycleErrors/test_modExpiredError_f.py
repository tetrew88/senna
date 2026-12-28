"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modLifeCycleErrors.modExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_modExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModExpiredError
    target = ModTarget()
