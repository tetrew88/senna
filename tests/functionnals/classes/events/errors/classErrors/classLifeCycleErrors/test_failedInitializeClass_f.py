"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.failedInitializeClass import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeClass_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeClass

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeClass
    target = MainClassTarget()
