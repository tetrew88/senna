"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classRegistryErrors.classRegistryOperationErrors.failedRegisterModClass import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterModClass_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterModClass

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterModClass
    target = ClassRegistryTarget()
