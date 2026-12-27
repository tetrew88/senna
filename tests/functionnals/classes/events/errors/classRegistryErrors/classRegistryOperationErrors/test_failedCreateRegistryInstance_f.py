"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classRegistryErrors.classRegistryOperationErrors.failedCreateRegistryInstance import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateRegistryInstance_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateRegistryInstance

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateRegistryInstance
    target = ClassRegistryTarget()
