"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceLifeCycleErrors.failedCloneInterface import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneInterface_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneInterface

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneInterface
    target = InterfaceTarget()
