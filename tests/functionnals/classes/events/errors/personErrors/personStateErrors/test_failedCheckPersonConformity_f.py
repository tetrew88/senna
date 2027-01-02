"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.failedCheckPersonConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckPersonConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckPersonConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckPersonConformity
    target = PersonTarget()
