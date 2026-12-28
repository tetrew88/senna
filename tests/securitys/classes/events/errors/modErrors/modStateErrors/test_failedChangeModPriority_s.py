"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.failedChangeModPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeModPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeModPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeModPriority
    target = ModTarget()
