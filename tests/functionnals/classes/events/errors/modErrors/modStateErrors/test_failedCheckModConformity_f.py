"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.failedCheckModConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckModConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckModConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckModConformity
    target = ModTarget()
