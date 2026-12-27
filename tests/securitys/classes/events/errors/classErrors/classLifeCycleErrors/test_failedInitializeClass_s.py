"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.failedInitializeClass import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeClass_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeClass

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeClass
    target = MainClassTarget()
