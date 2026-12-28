"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationLifeCycleErrors.failedCreateApplication import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateApplication_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateApplication

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateApplication
    target = ApplicationTarget()
