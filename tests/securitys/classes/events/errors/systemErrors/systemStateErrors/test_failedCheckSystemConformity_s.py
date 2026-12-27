"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.failedCheckSystemConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSystemConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSystemConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSystemConformity
    target = SystemTarget()
