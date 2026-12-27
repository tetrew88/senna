"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processLifeCycleErrors.processLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessLifeCycleError
    target = ProcessTarget()
