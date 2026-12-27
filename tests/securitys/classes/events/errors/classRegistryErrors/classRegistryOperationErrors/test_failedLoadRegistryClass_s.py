"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classRegistryErrors.classRegistryOperationErrors.failedLoadRegistryClass import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadRegistryClass_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadRegistryClass

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadRegistryClass
    target = ClassRegistryTarget()
