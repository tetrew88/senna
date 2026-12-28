"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationLifeCycleErrors.failedInitializeApplication import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeApplication_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeApplication

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeApplication
    target = ApplicationTarget()
