"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationOperationEvents.applicationCrashed import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationCrashed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationCrashed

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationCrashed
    target = ApplicationTarget()
