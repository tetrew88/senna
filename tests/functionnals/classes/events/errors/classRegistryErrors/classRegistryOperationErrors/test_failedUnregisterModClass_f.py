"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classRegistryErrors.classRegistryOperationErrors.failedUnregisterModClass import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterModClass_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterModClass

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterModClass
    target = ClassRegistryTarget()
