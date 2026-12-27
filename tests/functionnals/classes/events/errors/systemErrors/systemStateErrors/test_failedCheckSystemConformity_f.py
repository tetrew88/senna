"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.failedCheckSystemConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckSystemConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckSystemConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckSystemConformity
    target = SystemTarget()
