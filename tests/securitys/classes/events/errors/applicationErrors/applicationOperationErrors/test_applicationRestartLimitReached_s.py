"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationOperationErrors.applicationRestartLimitReached import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationRestartLimitReached_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationRestartLimitReached

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationRestartLimitReached
    target = ApplicationTarget()
