"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.failedCheckProcessConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckProcessConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckProcessConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckProcessConformity
    target = ProcessTarget()
