"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationLifeCycleErrors.applicationExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationExpiredError
    target = ApplicationTarget()
