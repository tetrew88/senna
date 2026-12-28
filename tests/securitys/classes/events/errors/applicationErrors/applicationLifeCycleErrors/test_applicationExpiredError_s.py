"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationLifeCycleErrors.applicationExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationExpiredError
    target = ApplicationTarget()
