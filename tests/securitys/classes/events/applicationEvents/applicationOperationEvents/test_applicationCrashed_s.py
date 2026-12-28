"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationOperationEvents.applicationCrashed import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationCrashed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationCrashed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationCrashed
    target = ApplicationTarget()
