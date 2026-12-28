"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationLifeCycleErrors.failedCloneApplication import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneApplication_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneApplication

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneApplication
    target = ApplicationTarget()
