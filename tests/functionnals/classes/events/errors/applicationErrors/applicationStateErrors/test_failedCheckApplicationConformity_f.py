"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.failedCheckApplicationConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckApplicationConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckApplicationConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckApplicationConformity
    target = ApplicationTarget()
