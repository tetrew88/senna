"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.systemComponentExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentExpiredError
    target = SystemComponentTarget()
