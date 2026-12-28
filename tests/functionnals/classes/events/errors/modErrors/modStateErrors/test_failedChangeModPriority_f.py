"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.failedChangeModPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeModPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeModPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeModPriority
    target = ModTarget()
