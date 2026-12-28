"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.failedChangeApplicationPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeApplicationPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeApplicationPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeApplicationPriority
    target = ApplicationTarget()
