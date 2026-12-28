"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.failedCheckModConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckModConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckModConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckModConformity
    target = ModTarget()
