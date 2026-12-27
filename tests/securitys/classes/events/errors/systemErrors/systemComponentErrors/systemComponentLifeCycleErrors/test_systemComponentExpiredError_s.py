"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.systemComponentExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentExpiredError
    target = SystemComponentTarget()
