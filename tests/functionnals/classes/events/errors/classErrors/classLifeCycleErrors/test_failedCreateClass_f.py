"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.failedCreateClass import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateClass_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateClass

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateClass
    target = MainClassTarget()
