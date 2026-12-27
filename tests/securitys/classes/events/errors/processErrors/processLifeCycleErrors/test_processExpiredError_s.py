"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processLifeCycleErrors.processExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessExpiredError
    target = ProcessTarget()
