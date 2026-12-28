"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationLifeCycleErrors.failedUpdateApplication import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateApplication_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateApplication

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateApplication
    target = ApplicationTarget()
