"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.failedCheckProcessConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckProcessConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckProcessConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckProcessConformity
    target = ProcessTarget()
