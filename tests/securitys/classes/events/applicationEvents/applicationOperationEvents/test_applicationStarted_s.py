"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationOperationEvents.applicationStarted import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationStarted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationStarted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationStarted
    target = ApplicationTarget()
