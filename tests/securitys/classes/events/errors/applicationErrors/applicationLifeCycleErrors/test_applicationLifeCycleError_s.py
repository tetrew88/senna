"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationLifeCycleErrors.applicationLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationLifeCycleError
    target = ApplicationTarget()
