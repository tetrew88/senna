"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationLifeCycleErrors.applicationLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationLifeCycleError
    target = ApplicationTarget()
