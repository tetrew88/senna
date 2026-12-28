"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.failedCheckApplicationConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckApplicationConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckApplicationConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckApplicationConformity
    target = ApplicationTarget()
