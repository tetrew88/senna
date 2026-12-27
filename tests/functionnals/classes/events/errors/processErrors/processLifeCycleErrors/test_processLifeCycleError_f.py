"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processLifeCycleErrors.processLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessLifeCycleError
    target = ProcessTarget()
