"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processLifeCycleErrors.processExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessExpiredError
    target = ProcessTarget()
