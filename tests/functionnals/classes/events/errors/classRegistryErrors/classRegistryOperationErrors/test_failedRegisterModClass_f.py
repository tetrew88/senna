"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classRegistryErrors.classRegistryOperationErrors.failedRegisterModClass import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterModClass_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterModClass

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterModClass
    target = ClassRegistryTarget()
