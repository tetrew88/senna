"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.failedChangeSystemPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeSystemPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeSystemPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeSystemPriority
    target = SystemTarget()
