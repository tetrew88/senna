"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationAccessErrors.failedInspectApplication import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectApplication_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectApplication

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectApplication
    target = ApplicationTarget()
