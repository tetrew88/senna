"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.failedChangeSystemComponentPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeSystemComponentPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeSystemComponentPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeSystemComponentPriority
    target = SystemComponentTarget()
