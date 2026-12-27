"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.systemComponentLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentLifeCycleError
    target = SystemComponentTarget()
