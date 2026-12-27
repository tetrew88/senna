"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.failedUpdateClass import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateClass_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateClass

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateClass
    target = MainClassTarget()
