"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationOperationEvents.applicationStopped import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationStopped_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationStopped

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationStopped
    target = ApplicationTarget()
