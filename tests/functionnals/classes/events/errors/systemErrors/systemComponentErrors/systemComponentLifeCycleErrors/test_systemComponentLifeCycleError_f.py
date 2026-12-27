"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.systemComponentLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentLifeCycleError
    target = SystemComponentTarget()
