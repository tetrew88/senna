"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.failedDeleteClass import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeleteClass_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeleteClass

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeleteClass
    target = MainClassTarget()
